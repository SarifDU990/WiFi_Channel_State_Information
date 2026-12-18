import argparse
import csv
import ctypes
import ctypes.wintypes as wt
import os
import socket
import struct
import threading
import time
from collections import Counter
from datetime import datetime

import serial


# Default configuration
DEFAULT_PORT = "COM6"
DEFAULT_BAUD = 921600
DEFAULT_ROUTER_IP = "192.168.0.1"
# Laptop Wi-Fi MAC consistently emits steady 802.11n HT (384-byte) frames during ICMP traffic
DEFAULT_TARGET_MAC = "4A:24:64:A0:E3:E8"
DEFAULT_CSI_LENGTH = 384                  # Keep fixed packet format; None keeps all lengths
DEFAULT_TRAFFIC_HZ = 60
DEFAULT_OUTPUT_ROOT = r"D:\Study Materials DU\Thesis\CSI_data_capture\CSI_Dataset\labelled_dataset"

HEADER = [
    "activity",
    "subject",
    "session",
    "sequence",
    "timestamp_us",
    "rssi",
    "channel",
    "mac",
    "csi_length",
    "first_word_invalid",
    "raw_bytes",
]


def start_icmp_traffic(router_ip, rate_hz, stop_event):
    """Send steady ICMP Echo requests to the router using Windows iphlpapi."""
    iphlp = ctypes.WinDLL("iphlpapi")
    iphlp.IcmpCreateFile.restype = wt.HANDLE
    iphlp.IcmpCloseHandle.argtypes = [wt.HANDLE]
    iphlp.IcmpSendEcho.argtypes = [
        wt.HANDLE,
        wt.DWORD,
        ctypes.c_void_p,
        wt.WORD,
        ctypes.c_void_p,
        ctypes.c_void_p,
        wt.DWORD,
        wt.DWORD,
    ]
    iphlp.IcmpSendEcho.restype = wt.DWORD

    handle = iphlp.IcmpCreateFile()
    ip_addr = struct.unpack("<I", socket.inet_aton(router_ip))[0]
    payload = ctypes.create_string_buffer(b"CSI_HAR")
    reply_buf = ctypes.create_string_buffer(64)
    interval = 1.0 / max(1, rate_hz)

    try:
        while not stop_event.is_set():
            t_start = time.perf_counter()
            iphlp.IcmpSendEcho(handle, ip_addr, payload, 7, None, reply_buf, 64, 50)
            elapsed = time.perf_counter() - t_start
            sleep_for = interval - elapsed
            if sleep_for > 0:
                stop_event.wait(sleep_for)
    finally:
        iphlp.IcmpCloseHandle(handle)


def parse_args():
    """Parse CLI arguments or prompt interactively when omitted."""
    parser = argparse.ArgumentParser(
        description="Controlled CSI Data Collection with activity labels and steady router traffic."
    )
    parser.add_argument("--activity", help="Activity label (e.g., empty, walking, sitting, standing)")
    parser.add_argument("--subject", default="S01", help="Subject ID (default: S01)")
    parser.add_argument("--session", default="1", help="Session number/ID (default: 1)")
    parser.add_argument("--duration", type=float, default=30.0, help="Recording duration in seconds (default: 30)")
    parser.add_argument("--prep", type=float, default=3.0, help="Countdown seconds before recording starts (default: 3)")
    parser.add_argument("--port", default=DEFAULT_PORT, help=f"Serial port (default: {DEFAULT_PORT})")
    parser.add_argument("--baud", type=int, default=DEFAULT_BAUD, help=f"Baud rate (default: {DEFAULT_BAUD})")
    parser.add_argument("--mac", default=DEFAULT_TARGET_MAC, help=f"Target TX MAC filter (default: {DEFAULT_TARGET_MAC}; 'ALL' for no filter)")
    parser.add_argument("--length", type=int, default=DEFAULT_CSI_LENGTH, help="Optional fixed csi_length filter (e.g., 256 or 384)")
    parser.add_argument("--router-ip", default=DEFAULT_ROUTER_IP, help=f"Router IP for ICMP traffic (default: {DEFAULT_ROUTER_IP})")
    parser.add_argument("--hz", type=int, default=DEFAULT_TRAFFIC_HZ, help=f"ICMP traffic rate in Hz (0 disables; default: {DEFAULT_TRAFFIC_HZ})")
    parser.add_argument("--out-dir", default=DEFAULT_OUTPUT_ROOT, help="Root output directory for labelled CSVs")
    return parser.parse_args()


def collect_session(args):
    """Run a timed, labelled CSI capture session and print capture quality stats."""
    activity = args.activity.strip().lower().replace(" ", "_")
    subject = args.subject.strip()
    session = args.session.strip()
    target_mac = None if args.mac.strip().upper() == "ALL" else args.mac.strip().upper()

    activity_dir = os.path.join(args.out_dir, activity)
    os.makedirs(activity_dir, exist_ok=True)
    ts_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"CSI_{activity}_{subject}_ses{session}_{ts_str}.csv"
    file_path = os.path.join(activity_dir, filename)

    print(f"\n=== Controlled CSI Capture ===")
    print(f"Activity : {activity} | Subject: {subject} | Session: {session}")
    print(f"Duration : {args.duration:.1f}s (after {args.prep:.1f}s countdown)")
    print(f"Filter   : MAC={target_mac or 'ALL'}, csi_length={args.length or 'ALL'}")
    print(f"Traffic  : {args.hz} Hz ICMP -> {args.router_ip}" if args.hz > 0 else "Traffic  : Disabled (passive)")
    print(f"Output   : {file_path}\n")

    stop_traffic = threading.Event()
    traffic_thread = None

    try:
        with serial.Serial(args.port, args.baud, timeout=1) as ser:
            print("Connecting to ESP32...")
            time.sleep(2.0)

            if args.hz > 0:
                traffic_thread = threading.Thread(
                    target=start_icmp_traffic,
                    args=(args.router_ip, args.hz, stop_traffic),
                    daemon=True,
                )
                traffic_thread.start()

            if args.prep > 0:
                for sec in range(int(args.prep), 0, -1):
                    print(f"Starting in {sec}...", flush=True)
                    time.sleep(1.0)
                rem = args.prep - int(args.prep)
                if rem > 0:
                    time.sleep(rem)

            ser.reset_input_buffer()
            print("RECORDING STARTED! Perform activity now...\n", flush=True)

            saved_count = 0
            total_csi_seen = 0
            length_counts = Counter()
            timestamps_us = []

            with open(file_path, "w", newline="", encoding="utf-8") as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(HEADER)

                start_time = time.time()
                last_print = start_time

                while (time.time() - start_time) < args.duration:
                    line = ser.readline().decode("utf-8", errors="replace").strip()
                    if not line.startswith("CSI,"):
                        continue

                    try:
                        row = next(csv.reader([line]))
                        if len(row) != 9:
                            continue

                        total_csi_seen += 1
                        mac = row[5].strip().upper()
                        csi_length = int(row[6])

                        if target_mac and mac != target_mac:
                            continue
                        if args.length and csi_length != args.length:
                            continue

                        sequence = int(row[1])
                        timestamp_us = int(row[2])
                        rssi = int(row[3])
                        channel = int(row[4])
                        first_word_invalid = int(row[7])
                        raw_bytes = row[8]

                        values = [int(x) for x in raw_bytes.split(";")]
                        if len(values) != csi_length:
                            continue

                        writer.writerow([
                            activity,
                            subject,
                            session,
                            sequence,
                            timestamp_us,
                            rssi,
                            channel,
                            mac,
                            csi_length,
                            first_word_invalid,
                            raw_bytes,
                        ])

                        saved_count += 1
                        length_counts[csi_length] += 1
                        timestamps_us.append(timestamp_us)

                        now = time.time()
                        if now - last_print >= 1.0:
                            elapsed = now - start_time
                            rate = saved_count / elapsed if elapsed > 0 else 0.0
                            print(
                                f"[{elapsed:5.1f}s / {args.duration:.1f}s] "
                                f"Saved: {saved_count} ({rate:.1f} Hz) | RSSI: {rssi} dBm",
                                flush=True,
                            )
                            last_print = now

                    except (ValueError, csv.Error):
                        continue

            print("\nRECORDING COMPLETE!")
            print(f"Total CSI packets seen (all MACs): {total_csi_seen}")
            print(f"Saved packets ({target_mac or 'ALL'}): {saved_count}")
            print(f"Effective rate: {saved_count / max(args.duration, 1e-6):.2f} Hz")
            print(f"CSI lengths saved: {dict(length_counts)}")
            if len(timestamps_us) >= 2:
                ts_sorted = sorted(t / 1e6 for t in timestamps_us)
                gaps = [ts_sorted[i + 1] - ts_sorted[i] for i in range(len(ts_sorted) - 1)]
                print(f"Max packet gap: {max(gaps):.3f}s | Median gap: {sorted(gaps)[len(gaps)//2]:.3f}s")

    except KeyboardInterrupt:
        print("\nRecording stopped early by user.")
    except serial.SerialException as err:
        print(f"Serial connection error: {err}")
    finally:
        stop_traffic.set()
        if traffic_thread is not None:
            traffic_thread.join(timeout=1.0)


def main():
    args = parse_args()
    if not args.activity:
        print("Examples of activity labels: empty, walking, sitting, standing, waving")
        args.activity = input("Enter activity label: ").strip()
        if not args.activity:
            raise ValueError("Activity label cannot be empty.")

        subj = input(f"Enter subject ID [{args.subject}]: ").strip()
        if subj:
            args.subject = subj

        ses = input(f"Enter session ID [{args.session}]: ").strip()
        if ses:
            args.session = ses

        dur = input(f"Enter duration in seconds [{args.duration:.0f}]: ").strip()
        if dur:
            args.duration = float(dur)

    collect_session(args)


if __name__ == "__main__":
    main()
