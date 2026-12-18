import csv
import glob
import os
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import savgol_filter


# Configuration
FOLDER = r"D:\Study Materials DU\Thesis\CSI_data_capture\CSI_Dataset"
TARGET_CSV = "CSI_20261216_091612.csv"  # Set to None to auto-select the latest CSI_*.csv
TARGET_MAC = "5C:E9:31:E4:A0:B4"        # TP-Link Router MAC (set to None for most frequent)
TARGET_CSI_LENGTH = 256                 # Set to None to auto-select most frequent length
MIN_ACTIVE_MEAN_MAG = 2.0               # Threshold to drop guard/DC null subcarriers
HAMPEL_WINDOW = 7                       # Odd window size for Hampel outlier filter
HAMPEL_N_SIGMA = 3.0                    # Outlier threshold in MAD-scaled std devs
SAVGOL_WINDOW = 7                       # Odd window size for Savitzky-Golay smoothing
SAVGOL_POLYORDER = 2


def resolve_csv_path(folder, target_csv):
    """Return the target CSV path or the most recently modified CSI_*.csv file."""
    if target_csv:
        path = os.path.join(folder, target_csv)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Target CSV not found: {path}")
        return path

    files = [
        f for f in glob.glob(os.path.join(folder, "CSI_*.csv"))
        if not f.endswith("_preprocessed.csv")
    ]
    if not files:
        raise FileNotFoundError("No CSI CSV file found in the dataset folder.")
    return max(files, key=os.path.getmtime)


def load_filtered_packets(csv_path, target_mac, target_length):
    """Load CSV, drop invalid leading bytes, and filter by MAC and CSI length."""
    records = []
    total_rows = 0

    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_rows += 1
            try:
                mac = row["mac"].strip().upper()
                if target_mac and mac != target_mac.upper():
                    continue

                csi_length = int(row["csi_length"])
                if target_length and csi_length != target_length:
                    continue

                raw = [int(x) for x in row["raw_bytes"].split(";") if x.strip()]
                if len(raw) != csi_length:
                    continue

                invalid = int(row["first_word_invalid"])
                if invalid == 1:
                    raw = raw[4:]
                raw = raw[: len(raw) - (len(raw) % 2)]
                if len(raw) < 2:
                    continue

                imag = np.array(raw[0::2], dtype=float)
                real = np.array(raw[1::2], dtype=float)

                records.append({
                    "mac": mac,
                    "length": csi_length,
                    "timestamp_us": int(row["timestamp_us"]),
                    "rssi": int(row["rssi"]),
                    "magnitude": np.hypot(real, imag),
                    "raw_phase": np.arctan2(imag, real),
                })
            except (ValueError, KeyError, TypeError):
                continue

    if not records:
        raise ValueError("No valid CSI packets matched the filtering criteria.")

    # Lock to the most frequent (MAC, length) if any setting was left automatic
    counts = Counter((r["mac"], r["length"]) for r in records)
    (selected_mac, selected_length), _ = counts.most_common(1)[0]
    filtered = [
        r for r in records
        if r["mac"] == selected_mac and r["length"] == selected_length
    ]

    sample_count = min(len(r["magnitude"]) for r in filtered)
    filtered = [r for r in filtered if len(r["magnitude"]) == sample_count]
    filtered.sort(key=lambda r: r["timestamp_us"])

    return filtered, total_rows, selected_mac, selected_length


def find_active_blocks(active_mask, min_len=3):
    """Find contiguous active subcarrier index blocks (e.g., LLTF and HT-LTF)."""
    blocks = []
    start = None
    n_samples = len(active_mask)
    for idx, is_active in enumerate(active_mask):
        if is_active and start is None:
            start = idx
        elif not is_active and start is not None:
            if idx - start >= min_len:
                blocks.append(np.arange(start, idx))
            start = None
    if start is not None and n_samples - start >= min_len:
        blocks.append(np.arange(start, n_samples))
    return blocks


def sanitize_phase_matrix(raw_phase_matrix, active_mask):
    """Unwrap phase per contiguous active segment and subtract linear CFO/SFO drift."""
    n_packets, n_samples = raw_phase_matrix.shape
    sanitized = np.full((n_packets, n_samples), np.nan, dtype=float)
    segments = find_active_blocks(active_mask, min_len=3)

    for p in range(n_packets):
        for seg in segments:
            unwrapped = np.unwrap(raw_phase_matrix[p, seg])
            slope, intercept = np.polyfit(seg, unwrapped, 1)
            sanitized[p, seg] = unwrapped - (slope * seg + intercept)

    return sanitized


def hampel_filter_2d(matrix, window_size=7, n_sigmas=3.0):
    """Replace per-subcarrier temporal outliers using a sliding-window Hampel filter."""
    n_packets, n_sub = matrix.shape
    half_w = window_size // 2
    cleaned = matrix.copy()
    outlier_count = 0

    for j in range(n_sub):
        col = matrix[:, j]
        for i in range(n_packets):
            lo = max(0, i - half_w)
            hi = min(n_packets, i + half_w + 1)
            window = col[lo:hi]
            median = np.median(window)
            mad = np.median(np.abs(window - median))
            sigma = 1.4826 * mad
            if sigma > 1e-8 and abs(col[i] - median) > n_sigmas * sigma:
                cleaned[i, j] = median
                outlier_count += 1

    return cleaned, outlier_count


def normalize_packets(amp_matrix, active_indices):
    """Normalize each LTF block per packet by its block mean to cancel AGC/MCS scaling jumps."""
    normalized = amp_matrix.copy()
    # Split active_indices into separate LTF blocks wherever guard gap > 4
    splits = np.where(np.diff(active_indices) > 4)[0] + 1
    blocks = np.split(np.arange(len(active_indices)), splits)

    for blk in blocks:
        block_means = np.mean(amp_matrix[:, blk], axis=1, keepdims=True)
        block_means = np.where(block_means < 1e-8, 1.0, block_means)
        normalized[:, blk] = amp_matrix[:, blk] / block_means

    return normalized


def smooth_2d(matrix, window_length=7, polyorder=2):
    """Apply Savitzky-Golay smoothing along the packet (time) axis per subcarrier."""
    n_packets = matrix.shape[0]
    if n_packets < window_length:
        win = n_packets if n_packets % 2 == 1 else max(3, n_packets - 1)
    else:
        win = window_length
    if win <= polyorder:
        return matrix.copy()
    return savgol_filter(matrix, window_length=win, polyorder=polyorder, axis=0)


def main():
    csv_path = resolve_csv_path(FOLDER, TARGET_CSV)
    packets, total_rows, mac, csi_len = load_filtered_packets(
        csv_path, TARGET_MAC, TARGET_CSI_LENGTH
    )

    timestamps_s = np.array([p["timestamp_us"] for p in packets], dtype=float) / 1e6
    elapsed_s = timestamps_s - timestamps_s[0]
    rssi = np.array([p["rssi"] for p in packets], dtype=int)

    raw_amp = np.array([p["magnitude"] for p in packets], dtype=float)
    raw_phase = np.array([p["raw_phase"] for p in packets], dtype=float)

    # 1. Remove guard/DC null subcarriers
    active_mask = raw_amp.mean(axis=0) > MIN_ACTIVE_MEAN_MAG
    active_indices = np.where(active_mask)[0]

    # 2. Linear phase sanitization before slicing to active subcarriers
    sanitized_phase_full = sanitize_phase_matrix(raw_phase, active_mask)
    active_amp_raw = raw_amp[:, active_indices]
    active_phase_raw = sanitized_phase_full[:, active_indices]

    # 3. Per-packet, per-block AGC/MCS gain normalization on amplitude
    active_amp_norm = normalize_packets(active_amp_raw, active_indices)

    # 4. Hampel outlier removal on normalized amplitude & sanitized phase
    amp_no_outliers, amp_outliers = hampel_filter_2d(
        active_amp_norm, window_size=HAMPEL_WINDOW, n_sigmas=HAMPEL_N_SIGMA
    )
    phase_no_outliers, phase_outliers = hampel_filter_2d(
        active_phase_raw, window_size=HAMPEL_WINDOW, n_sigmas=HAMPEL_N_SIGMA
    )

    # 5. Noise reduction (Savitzky-Golay smoothing across packets)
    amp_clean = smooth_2d(amp_no_outliers, SAVGOL_WINDOW, SAVGOL_POLYORDER)
    phase_clean = smooth_2d(phase_no_outliers, SAVGOL_WINDOW, SAVGOL_POLYORDER)

    # 6. Save preprocessed dataset for Feature Extraction / ML
    stem = os.path.splitext(os.path.basename(csv_path))[0]
    out_npz = os.path.join(FOLDER, f"{stem}_preprocessed.npz")
    np.savez(
        out_npz,
        mac=mac,
        csi_length=csi_len,
        timestamps_s=elapsed_s,
        rssi=rssi,
        active_indices=active_indices,
        amp_raw=active_amp_raw,
        amp_clean=amp_clean,
        phase_sanitized=phase_no_outliers,
        phase_clean=phase_clean,
    )

    print(f"Input CSV: {csv_path}")
    print(f"Total CSV rows: {total_rows} | Filtered ({mac}, len={csi_len}): {len(packets)}")
    print(f"Complex samples: {raw_amp.shape[1]} -> Active subcarriers kept: {len(active_indices)}")
    print(f"Outliers replaced -> Amplitude: {amp_outliers} | Sanitized Phase: {phase_outliers}")
    print(f"Preprocessed dataset saved: {out_npz}")

    # 7. Before vs After Preprocessing Visualization
    top_local = np.argsort(amp_clean.std(axis=0))[-3:]
    sample_idx = int(top_local[-1])  # Highest-variation active subcarrier
    orig_sample_num = int(active_indices[sample_idx])

    fig, axes = plt.subplots(2, 2, figsize=(14, 8))

    # Top-left: Raw Active Amplitude Heatmap
    im1 = axes[0, 0].imshow(
        active_amp_raw.T, aspect="auto", origin="lower", cmap="viridis", interpolation="nearest"
    )
    axes[0, 0].set_title(f"Before: Raw Active Amplitude ({mac})")
    axes[0, 0].set_xlabel("Packet Index")
    axes[0, 0].set_ylabel("Active Subcarrier Index")
    fig.colorbar(im1, ax=axes[0, 0], label="Raw Magnitude")

    # Top-right: Preprocessed Amplitude Heatmap
    im2 = axes[0, 1].imshow(
        amp_clean.T, aspect="auto", origin="lower", cmap="viridis", interpolation="nearest"
    )
    axes[0, 1].set_title("After: AGC-Normalized + Denoised Amplitude")
    axes[0, 1].set_xlabel("Packet Index")
    axes[0, 1].set_ylabel("Active Subcarrier Index")
    fig.colorbar(im2, ax=axes[0, 1], label="Normalized Magnitude")

    # Bottom-left: Single Subcarrier Amplitude Before vs After
    axes[1, 0].plot(active_amp_norm[:, sample_idx], label="AGC-Normalized (noisy)", alpha=0.55)
    axes[1, 0].plot(amp_clean[:, sample_idx], label="Hampel + SavGol Cleaned", linewidth=1.8)
    axes[1, 0].set_title(f"Amplitude Denoising (Sample {orig_sample_num})")
    axes[1, 0].set_xlabel("Packet Index")
    axes[1, 0].set_ylabel("Normalized Amplitude")
    axes[1, 0].legend(loc="upper right")
    axes[1, 0].grid(True)

    # Bottom-right: Single Subcarrier Sanitized Phase Before vs After
    axes[1, 1].plot(active_phase_raw[:, sample_idx], label="Sanitized Phase (raw)", alpha=0.55)
    axes[1, 1].plot(phase_clean[:, sample_idx], label="Hampel + SavGol Cleaned", linewidth=1.8)
    axes[1, 1].set_title(f"Phase Denoising (Sample {orig_sample_num})")
    axes[1, 1].set_xlabel("Packet Index")
    axes[1, 1].set_ylabel("Sanitized Phase (rad)")
    axes[1, 1].legend(loc="upper right")
    axes[1, 1].grid(True)

    plt.tight_layout()
    out_png = os.path.join(FOLDER, "CSI_Preprocessing_Comparison.png")
    plt.savefig(out_png)
    plt.show()
    print(f"Comparison plot saved: {out_png}")


if __name__ == "__main__":
    main()
