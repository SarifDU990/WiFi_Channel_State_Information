
import csv
import glob
import os
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np


def sanitize_phase_matrix(raw_phase_matrix, active_mask):
    """Unwrap phase along contiguous active segments and remove linear CFO/SFO trend."""
    n_packets, n_samples = raw_phase_matrix.shape
    sanitized = np.full((n_packets, n_samples), np.nan, dtype=float)

    # Split active mask into contiguous segments to avoid unwrapping across null/guard gaps
    segments = []
    start = None
    for idx, is_active in enumerate(active_mask):
        if is_active and start is None:
            start = idx
        elif not is_active and start is not None:
            if idx - start >= 3:
                segments.append(np.arange(start, idx))
            start = None
    if start is not None and n_samples - start >= 3:
        segments.append(np.arange(start, n_samples))

    for p in range(n_packets):
        for seg in segments:
            unwrapped = np.unwrap(raw_phase_matrix[p, seg])
            # Linear least-squares removal: phi_hat(k) = phi(k) - (a*k + b)
            slope, intercept = np.polyfit(seg, unwrapped, 1)
            sanitized[p, seg] = unwrapped - (slope * seg + intercept)

    return sanitized


# 1. Select CSI CSV file and target transmitter MAC (TP-Link Router)
folder = r"D:\Study Materials DU\Thesis\CSI_data_capture\CSI_Dataset"
TARGET_CSV = "CSI_20261216_091612.csv"  # Set to None to auto-select the latest CSI_*.csv
TARGET_MAC = "5C:E9:31:E4:A0:B4"        # Set to None to auto-select the most frequent MAC

if TARGET_CSV:
    csv_file = os.path.join(folder, TARGET_CSV)
    if not os.path.exists(csv_file):
        raise FileNotFoundError(f"Target CSV not found: {csv_file}")
else:
    files = glob.glob(os.path.join(folder, "CSI_*.csv"))
    if not files:
        raise FileNotFoundError("No CSI CSV file found in the dataset folder.")
    csv_file = max(files, key=os.path.getmtime)

print("Reading:", csv_file)


# 2. Read CSV records
records = []

with open(csv_file, "r", newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        try:
            raw = [int(x) for x in row["raw_bytes"].split(";") if x.strip()]

            if len(raw) != int(row["csi_length"]):
                continue

            timestamp = int(row["timestamp_us"])
            invalid = int(row["first_word_invalid"])

            # Exclude the first 4 bytes when marked invalid
            if invalid == 1:
                raw = raw[4:]

            # Keep only complete pairs
            raw = raw[:len(raw) - (len(raw) % 2)]

            if len(raw) < 2:
                continue

            # ESP32 CSI buffer stores signed int8 (Imag, Real) pairs
            imag = np.array(raw[0::2], dtype=float)
            real = np.array(raw[1::2], dtype=float)

            magnitude = np.hypot(real, imag).tolist()
            raw_phase = np.arctan2(imag, real).tolist()

            records.append({
                "mac": row["mac"],
                "length": int(row["csi_length"]),
                "timestamp": timestamp,
                "magnitude": magnitude,
                "raw_phase": raw_phase
            })

        except (ValueError, KeyError, TypeError):
            continue


if not records:
    raise ValueError("No valid CSI records found. Check CSV format.")


# 3. Filter by target MAC (if set) and select the most frequent CSI length
if TARGET_MAC:
    mac_records = [r for r in records if r["mac"].upper() == TARGET_MAC.upper()]
    if not mac_records:
        raise ValueError(f"No valid CSI records found for MAC {TARGET_MAC}.")
    counts = Counter((r["mac"], r["length"]) for r in mac_records)
else:
    counts = Counter((r["mac"], r["length"]) for r in records)

(selected_mac, selected_length), _ = counts.most_common(1)[0]

selected = [
    r for r in records
    if r["mac"] == selected_mac
    and r["length"] == selected_length
]

# Ensure equal sample count for comparison
sample_count = min(len(r["magnitude"]) for r in selected)

selected = [
    r for r in selected
    if len(r["magnitude"]) == sample_count
]

selected.sort(key=lambda r: r["timestamp"])

print("Selected MAC:", selected_mac)
print("CSI length:", selected_length)
print("Selected packets:", len(selected))
print("Complex samples per packet:", sample_count)


# 4. Graph 1: Magnitude vs Complex Sample Index
first_packet = selected[0]["magnitude"]

plt.figure(figsize=(12, 5))
plt.plot(range(len(first_packet)), first_packet)
plt.xlabel("Complex Sample Index")
plt.ylabel("CSI Magnitude")
plt.title(f"CSI Magnitude vs Complex Sample Index ({selected_mac}, len={selected_length})")
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(folder, "CSI_Magnitude_vs_Sample.png"))
plt.show()


# 5. Graph 2: Average Magnitude vs Time
start_time = selected[0]["timestamp"]

times = [
    (r["timestamp"] - start_time) / 1_000_000
    for r in selected
]

average_magnitudes = [
    sum(r["magnitude"]) / len(r["magnitude"])
    for r in selected
]

plt.figure(figsize=(12, 5))
plt.plot(times, average_magnitudes, marker=".", markersize=3)
plt.xlabel("Elapsed Time (seconds)")
plt.ylabel("Mean CSI Magnitude")
plt.title(f"Mean CSI Magnitude vs Time ({selected_mac}, len={selected_length})")
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(folder, "CSI_Magnitude_vs_Time.png"))
plt.show()


# Prepare matrices for multi-packet Amplitude Heatmap and Phase Analysis
mag_matrix = np.array([r["magnitude"] for r in selected], dtype=float)
raw_phase_matrix = np.array([r["raw_phase"] for r in selected], dtype=float)

# Identify active samples (exclude guard/DC null subcarriers with near-zero mean magnitude)
active_mask = mag_matrix.mean(axis=0) > 2.0
active_indices = np.where(active_mask)[0]
sanitized_phase_matrix = sanitize_phase_matrix(raw_phase_matrix, active_mask)

# Pick up to 4 active samples with highest amplitude variance across packets
if len(active_indices) >= 4:
    stds = mag_matrix[:, active_indices].std(axis=0)
    top_indices = np.sort(active_indices[np.argsort(stds)[-4:]])
else:
    top_indices = active_indices


# 6. Graph 3: Amplitude Heatmap + Active Subcarriers Across Packets
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

im = ax1.imshow(
    mag_matrix.T,
    aspect="auto",
    origin="lower",
    cmap="viridis",
    interpolation="nearest"
)
ax1.set_xlabel("Packet Index")
ax1.set_ylabel("Complex Sample Index")
ax1.set_title(
    f"CSI Amplitude Heatmap Across Packets ({selected_mac}, len={selected_length}, n={len(selected)})"
)
fig.colorbar(im, ax=ax1, label="CSI Magnitude")

for idx in top_indices:
    ax2.plot(mag_matrix[:, idx], label=f"Sample {idx}", linewidth=1.2)
ax2.set_xlabel("Packet Index")
ax2.set_ylabel("CSI Magnitude")
ax2.set_title("Selected Active Samples: Magnitude Across Packets (Guard/DC Nulls Excluded)")
ax2.legend(loc="upper right", ncol=len(top_indices))
ax2.grid(True)

plt.tight_layout()
plt.savefig(os.path.join(folder, "CSI_Amplitude_Heatmap.png"))
plt.show()


# 7. Graph 4: CSI Phase Analysis (Raw vs Sanitized Phase)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

sample_x = np.arange(sample_count)
raw_p0 = np.where(active_mask, raw_phase_matrix[0], np.nan)
san_p0 = sanitized_phase_matrix[0]

ax1.plot(sample_x, raw_p0, label="Raw Wrapped Phase (rad)", alpha=0.7)
ax1.plot(sample_x, san_p0, label="Sanitized Phase (linear trend removed)", linewidth=1.6)
ax1.set_xlabel("Complex Sample Index")
ax1.set_ylabel("Phase (radians)")
ax1.set_title(f"Single-Packet CSI Phase Profile ({selected_mac}, len={selected_length})")
ax1.legend(loc="upper right")
ax1.grid(True)

for idx in top_indices:
    ax2.plot(sanitized_phase_matrix[:, idx], label=f"Sample {idx}", linewidth=1.2)
ax2.set_xlabel("Packet Index")
ax2.set_ylabel("Sanitized Phase (radians)")
ax2.set_title("Selected Active Samples: Sanitized Phase Across Packets")
ax2.legend(loc="upper right", ncol=len(top_indices))
ax2.grid(True)

plt.tight_layout()
plt.savefig(os.path.join(folder, "CSI_Phase_Analysis.png"))
plt.show()


print("\nVisualization completed!")
