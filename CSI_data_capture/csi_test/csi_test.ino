
#include <WiFi.h>
#include "esp_wifi.h"
#include "esp_timer.h"

// Replace with your Wi-Fi credentials
const char* ssid = "2.4 CSEDU_Guest";
const char* password = "@csedu@0495";

#define MAX_CSI_LEN 384
#define QUEUE_SIZE 10

struct CSI_Packet {
  uint32_t sequence;
  uint64_t timestamp_us;
  int8_t rssi;
  uint8_t channel;
  uint8_t mac[6];
  uint16_t len;
  bool first_word_invalid;
  int8_t csi[MAX_CSI_LEN];
};

QueueHandle_t csiQueue;

volatile uint32_t packetSequence = 0;
volatile uint32_t droppedPackets = 0;

// CSI receiving callback
void onCSI(void* ctx, wifi_csi_info_t* data) {

  if (data == nullptr || data->buf == nullptr) {
    return;
  }

  if (data->len == 0 || data->len > MAX_CSI_LEN) {
    return;
  }

  CSI_Packet packet = {};

  packet.sequence = ++packetSequence;
  packet.timestamp_us = esp_timer_get_time();
  packet.rssi = data->rx_ctrl.rssi;
  packet.channel = data->rx_ctrl.channel;
  packet.len = data->len;
  packet.first_word_invalid = data->first_word_invalid;

  memcpy(packet.mac, data->mac, 6);
  memcpy(packet.csi, data->buf, data->len);

  // Keep callback short: send packet to queue
  if (xQueueSend(csiQueue, &packet, 0) != pdTRUE) {
    droppedPackets++;
  }
}

void setup() {

  Serial.begin(921600);
  delay(1000);

  csiQueue = xQueueCreate(
    QUEUE_SIZE,
    sizeof(CSI_Packet)
  );

  if (csiQueue == nullptr) {
    Serial.println("# ERROR: Queue creation failed");
    return;
  }

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  Serial.println("# Connecting to Wi-Fi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }

  Serial.println("# WiFi Connected");
  Serial.println("# Configuring CSI");

  wifi_csi_config_t config = {};

  config.lltf_en = true;
  config.htltf_en = true;
  config.stbc_htltf2_en = true;
  config.ltf_merge_en = true;
  config.channel_filter_en = false;
  config.manu_scale = false;
  config.shift = 0;

  esp_err_t result;

  result = esp_wifi_set_promiscuous(true);
  Serial.printf("# Promiscuous: %d\n", result);

  result = esp_wifi_set_csi_config(&config);
  Serial.printf("# CSI Config: %d\n", result);

  result = esp_wifi_set_csi_rx_cb(&onCSI, nullptr);
  Serial.printf("# CSI Callback: %d\n", result);

  result = esp_wifi_set_csi(true);
  Serial.printf("# CSI Enable: %d\n", result);

  // CSV header
  Serial.println(
    "# CSI data format: CSI,seq,timestamp_us,rssi,channel,mac,len,first_word_invalid,raw_bytes"
  );

  Serial.println(
    "# CSV_DATA_START"
  );
}

void loop() {

  if (csiQueue == nullptr) {
    delay(1000);
    return;
  }

  CSI_Packet packet;

  if (xQueueReceive(csiQueue, &packet, pdMS_TO_TICKS(100))) {

    // Packet metadata
    Serial.printf(
      "CSI,%lu,%llu,%d,%u,",
      (unsigned long)packet.sequence,
      (unsigned long long)packet.timestamp_us,
      packet.rssi,
      packet.channel
    );

    // Source MAC address
    for (int i = 0; i < 6; i++) {
      Serial.printf("%02X", packet.mac[i]);
      if (i < 5) Serial.print(":");
    }

    Serial.printf(
      ",%u,%u,\"",
      packet.len,
      packet.first_word_invalid ? 1 : 0
    );

    // Raw signed CSI bytes
    for (int i = 0; i < packet.len; i++) {
      Serial.print((int)packet.csi[i]);

      if (i < packet.len - 1) {
        Serial.print(";");
      }
    }

    Serial.println("\"");
  }
}
