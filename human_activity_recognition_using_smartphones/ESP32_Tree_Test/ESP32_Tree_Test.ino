#include <Arduino.h>
#include <algorithm>
#include <esp_timer.h>

#include "tree_model.h"
#include "test_vectors.h"

int64_t latencyUs[NUM_TESTS];

void setup() {
  Serial.begin(115200);
  delay(1500);

  Serial.println();

  int pythonMatch = 0;

  for (int i = 0; i < NUM_TESTS; i++) {
      int prediction = predictActivity(testX[i]);

      if (prediction == pythonPred[i]) {
          pythonMatch++;
      }
  }

Serial.printf(
    "Python-ESP32 agreement: %.2f%% (%d/%d)\n",
    100.0 * pythonMatch / NUM_TESTS,
    pythonMatch,
    NUM_TESTS
);
  Serial.println("=== ESP32 Decision Tree Benchmark ===");

  uint32_t heapBefore = ESP.getFreeHeap();
  int correct = 0;

  // Warm-up: first few predictions are not timed.
  for (int i = 0; i < 5 && i < NUM_TESTS; i++) {
    predictActivity(testX[i]);
  }

  // Run predictions on the exported test samples.
  for (int i = 0; i < NUM_TESTS; i++) {
    int64_t start = esp_timer_get_time();
    int prediction = predictActivity(testX[i]);
    int64_t end = esp_timer_get_time();

    latencyUs[i] = end - start;

    if (prediction == testY[i]) {
      correct++;
    }

    Serial.printf(
      "Sample %d: expected=%d, predicted=%d, latency=%lld us\n",
      i + 1,
      testY[i],
      prediction,
      (long long)latencyUs[i]
    );
  }

  uint32_t heapAfter = ESP.getFreeHeap();

  // Sort the latency values to calculate percentiles.
  std::sort(latencyUs, latencyUs + NUM_TESTS);

  double medianUs;
  if (NUM_TESTS % 2 == 0) {
    medianUs = (
      latencyUs[NUM_TESTS / 2 - 1] +
      latencyUs[NUM_TESTS / 2]
    ) / 2.0;
  } else {
    medianUs = latencyUs[NUM_TESTS / 2];
  }

  int p95Index = (95 * NUM_TESTS + 99) / 100 - 1;
  if (p95Index >= NUM_TESTS) {
    p95Index = NUM_TESTS - 1;
  }

  Serial.println();
  Serial.println("=== Benchmark Results ===");

  Serial.printf(
    "Hardware accuracy: %.2f%% (%d/%d)\n",
    100.0 * correct / NUM_TESTS,
    correct,
    NUM_TESTS
  );

  Serial.printf(
    "Median inference latency: %.2f us\n",
    medianUs
  );

  Serial.printf(
    "P95 inference latency: %lld us\n",
    (long long)latencyUs[p95Index]
  );

  Serial.printf("Free heap before: %u bytes\n", heapBefore);
  Serial.printf("Free heap after: %u bytes\n", heapAfter);
  Serial.printf("Minimum free heap: %u bytes\n",
                ESP.getMinFreeHeap());

  Serial.printf("Sketch size: %u bytes\n", ESP.getSketchSize());
  Serial.printf("Free sketch space: %u bytes\n",
                ESP.getFreeSketchSpace());

  Serial.println("Benchmark completed.");
}

void loop() {
  delay(1000);
}