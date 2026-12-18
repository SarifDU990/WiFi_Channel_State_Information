
import serial
import csv
import os
import time
from datetime import datetime

# ESP32 configuration
SERIAL_PORT = "COM6"
BAUD_RATE = 921600

# Dataset folder
OUTPUT_DIR = r"D:\Study Materials DU\Thesis\CSI_data_capture\CSI_Dataset"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Unique CSV filename
filename = "CSI_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".csv"
file_path = os.path.join(OUTPUT_DIR, filename)

# CSV columns
header = [
    "sequence",
    "timestamp_us",
    "rssi",
    "channel",
    "mac",
    "csi_length",
    "first_word_invalid",
    "raw_bytes"
]

print("Connecting to ESP32...")

try:
    with serial.Serial(
        SERIAL_PORT,
        BAUD_RATE,
        timeout=2
    ) as ser:

        # ESP32 may reset when serial port opens
        time.sleep(2)
        ser.reset_input_buffer()

        print("ESP32 Connected!")
        print("Saving CSI data to:", file_path)
        print("Press CTRL+C to stop recording.\n")

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.writer(csv_file)
            writer.writerow(header)

            packet_count = 0
            start_time = time.time()

            while True:
                line = ser.readline().decode(
                    "utf-8",
                    errors="replace"
                ).strip()

                if not line.startswith("CSI,"):
                    continue

                try:
                    row = next(csv.reader([line]))

                    if len(row) != 9:
                        continue

                    sequence = int(row[1])
                    timestamp_us = int(row[2])
                    rssi = int(row[3])
                    channel = int(row[4])
                    mac = row[5]
                    csi_length = int(row[6])
                    first_word_invalid = int(row[7])
                    raw_bytes = row[8]

                    values = [
                        int(x) for x in raw_bytes.split(";")
                    ]

                    if len(values) != csi_length:
                        continue

                    writer.writerow([
                        sequence,
                        timestamp_us,
                        rssi,
                        channel,
                        mac,
                        csi_length,
                        first_word_invalid,
                        raw_bytes
                    ])

                    packet_count += 1

                    if packet_count % 20 == 0:
                        csv_file.flush()

                        elapsed = time.time() - start_time

                        print(
                            f"Packets: {packet_count} | "
                            f"Elapsed: {elapsed:.1f}s | "
                            f"RSSI: {rssi} dBm"
                        )

                except (ValueError, csv.Error) as error:
                    print("Invalid packet:", error)

except KeyboardInterrupt:
    print("\nRecording stopped by user.")

except serial.SerialException as error:
    print("Serial connection error:", error)

finally:
    print("CSI recording finished.")