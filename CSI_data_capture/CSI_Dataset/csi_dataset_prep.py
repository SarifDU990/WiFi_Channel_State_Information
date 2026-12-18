import csv
import glob
import json
import os
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import median_filter

from csi_preprocessing import (
    load_filtered_packets,
    normalize_packets,
    sanitize_phase_matrix,
    smooth_2d,
)


# Configuration (Yesterday's Home Mobile-TX Dataset on Sharif.... Wi-Fi)
FOLDER = r"D:\Study Materials DU\Thesis\CSI_data_capture\CSI_Dataset"
DATASET_ROOT = os.path.join(FOLDER, "labelled_dataset")
ACTIVITIES = ["empty", "walking", "sitting", "standing"]
TARGET_MAC = "CA:32:FD:64:4B:C1"
TARGET_CSI_LENGTH = 384
TARGET_SESSIONS = {"3", "4"}  # Set to None to include all valid sessions >= MIN_PACKETS
MIN_PACKETS = 80
MIN_ACTIVE_MEAN_MAG = 2.0

# Sliding-window segmentation
WINDOW_SIZE = 16
STEP_SIZE = 4
N_FREQ_BANDS = 12


def fast_hampel_2d(matrix, window_size=7, n_sigmas=3.0):
    """Vectorized Hampel outlier filter along the packet (time) axis."""
    med = median_filter(matrix, size=(window_size, 1), mode="nearest")
    mad = median_filter(np.abs(matrix - med), size=(window_size, 1), mode="nearest")
    sigma = 1.4826 * mad
    cleaned = matrix.copy()
    mask = (sigma > 1e-8) & (np.abs(matrix - med) > n_sigmas * sigma)
    cleaned[mask] = med[mask]
    return cleaned


def discover_valid_recordings(dataset_root):
    """Discover clean labelled CSV files matching target MAC, length, and sessions."""
    recordings = []
    skipped = []

    for label_idx, activity in enumerate(ACTIVITIES):
        pattern = os.path.join(dataset_root, activity, "CSI_*.csv")
        for csv_path in sorted(glob.glob(pattern)):
            try:
                with open(csv_path, "r", newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    first_row = next(reader, None)
                    if first_row is None:
                        skipped.append((os.path.basename(csv_path), "empty file"))
                        continue
                    session_id = first_row.get("session", "").strip()
                    subject_id = first_row.get("subject", "S01").strip()

                if TARGET_SESSIONS is not None and session_id not in TARGET_SESSIONS:
                    skipped.append((os.path.basename(csv_path), f"session={session_id} excluded"))
                    continue

                packets, _, mac, clen = load_filtered_packets(
                    csv_path, TARGET_MAC, TARGET_CSI_LENGTH
                )
                if len(packets) < MIN_PACKETS:
                    skipped.append((os.path.basename(csv_path), f"only {len(packets)} packets"))
                    continue

                recordings.append({
                    "path": csv_path,
                    "filename": os.path.basename(csv_path),
                    "activity": activity,
                    "label": label_idx,
                    "subject": subject_id,
                    "session": session_id,
                    "mac": mac,
                    "csi_length": clen,
                    "packets": packets,
                })
            except ValueError as err:
                skipped.append((os.path.basename(csv_path), str(err)))

    return recordings, skipped


def extract_window_features(amp_win, phase_win):
    """Extract temporal-dynamic and subcarrier-band features from one (W, S) window."""
    feats = []

    # 1. Temporal dynamics (amplitude & sanitized phase)
    for mat in (amp_win, phase_win):
        t_std = np.std(mat, axis=0)
        t_iqr = np.percentile(mat, 75, axis=0) - np.percentile(mat, 25, axis=0)
        t_rng = np.max(mat, axis=0) - np.min(mat, axis=0)
        diffs = np.diff(mat, axis=0)
        t_rms_diff = np.sqrt(np.mean(diffs ** 2, axis=0))

        # Mean-crossing rate along time per subcarrier
        centered = mat - np.mean(mat, axis=0, keepdims=True)
        mcr = np.mean(np.diff(np.signbit(centered), axis=0), axis=0)

        for stat_vec in (t_std, t_iqr, t_rng, t_rms_diff, mcr):
            feats.extend([float(np.mean(stat_vec)), float(np.std(stat_vec)), float(np.max(stat_vec))])

        # Spectral energy ratio (non-DC AC power vs total AC power)
        fft_mag = np.abs(np.fft.rfft(centered, axis=0))[1:, :]
        total_ac = np.sum(fft_mag ** 2) + 1e-8
        half = max(1, fft_mag.shape[0] // 2)
        high_ac = np.sum(fft_mag[half:, :] ** 2)
        feats.append(float(high_ac / total_ac))
        feats.append(float(np.mean(np.sum(fft_mag ** 2, axis=0))))

    # 2. Subcarrier-level spatial structure (PCA top-2 variance ratio of centered amp)
    amp_c = amp_win - np.mean(amp_win, axis=0, keepdims=True)
    cov = np.cov(amp_c, rowvar=False)
    eigvals = np.sort(np.maximum(np.linalg.eigvalsh(cov), 0.0))[::-1]
    eig_sum = np.sum(eigvals) + 1e-8
    feats.append(float(eigvals[0] / eig_sum))
    feats.append(float((eigvals[0] + eigvals[1]) / eig_sum))

    # 3. Frequency-band posture profile (mean & std across N_FREQ_BANDS subcarrier groups)
    amp_bands = np.array_split(amp_win, N_FREQ_BANDS, axis=1)
    ph_bands = np.array_split(phase_win, N_FREQ_BANDS, axis=1)
    for b in amp_bands:
        feats.append(float(np.mean(b)))
        feats.append(float(np.std(b)))
    for b in ph_bands:
        feats.append(float(np.mean(b)))
        feats.append(float(np.std(b)))

    return np.array(feats, dtype=np.float32)


def get_feature_names():
    """Return human-readable names matching extract_window_features order."""
    names = []
    for prefix in ("amp", "phase"):
        for stat in ("tstd", "tiqr", "trng", "rmsdiff", "mcr"):
            for agg in ("mean", "std", "max"):
                names.append(f"{prefix}_{stat}_{agg}")
        names.append(f"{prefix}_high_freq_ratio")
        names.append(f"{prefix}_ac_power_mean")
    names.extend(["amp_pca1_ratio", "amp_pca12_ratio"])
    for prefix in ("amp", "phase"):
        for b in range(N_FREQ_BANDS):
            names.append(f"{prefix}_band{b}_mean")
            names.append(f"{prefix}_band{b}_std")
    return names


def main():
    recordings, skipped = discover_valid_recordings(DATASET_ROOT)
    if not recordings:
        raise RuntimeError("No valid recordings found for dataset preparation.")

    print("=== Discovered Recordings ===")
    for r in recordings:
        print(
            f"  [{r['activity']:8s}] {r['filename']} | subj={r['subject']} ses={r['session']} "
            f"| n={len(r['packets'])}"
        )
    if skipped:
        print(f"\nSkipped {len(skipped)} non-target/short/empty files:")
        for fname, reason in skipped:
            print(f"  - {fname}: {reason}")

    # Common active subcarrier mask across all recordings
    mean_spectra = []
    for r in recordings:
        raw_amp = np.array([p["magnitude"] for p in r["packets"]], dtype=float)
        mean_spectra.append(raw_amp.mean(axis=0))
    common_active_mask = np.min(np.vstack(mean_spectra), axis=0) > MIN_ACTIVE_MEAN_MAG
    active_indices = np.where(common_active_mask)[0]
    print(f"\nCommon active subcarriers: {len(active_indices)} / {len(common_active_mask)}")

    # Preprocess each recording and slice into sliding windows
    X_windows = []
    X_features = []
    y_labels = []
    sessions = []
    subjects = []
    file_ids = []
    win_starts = []
    win_ends = []
    file_lengths = []

    for fid, r in enumerate(recordings):
        pkts = r["packets"]
        raw_amp = np.array([p["magnitude"] for p in pkts], dtype=float)
        raw_ph = np.array([p["raw_phase"] for p in pkts], dtype=float)

        san_ph = sanitize_phase_matrix(raw_ph, common_active_mask)[:, active_indices]
        amp_norm = normalize_packets(raw_amp[:, active_indices], active_indices)
        amp_clean = smooth_2d(fast_hampel_2d(amp_norm))
        ph_clean = smooth_2d(fast_hampel_2d(san_ph))

        n_pkt = amp_clean.shape[0]
        file_lengths.append(n_pkt)

        for start in range(0, n_pkt - WINDOW_SIZE + 1, STEP_SIZE):
            end = start + WINDOW_SIZE
            amp_w = amp_clean[start:end]
            ph_w = ph_clean[start:end]

            X_windows.append(np.stack([amp_w, ph_w], axis=-1).astype(np.float32))
            X_features.append(extract_window_features(amp_w, ph_w))
            y_labels.append(r["label"])
            sessions.append(r["session"])
            subjects.append(r["subject"])
            file_ids.append(fid)
            win_starts.append(start)
            win_ends.append(end)

    X_windows = np.array(X_windows, dtype=np.float32)
    X_features = np.array(X_features, dtype=np.float32)
    y_labels = np.array(y_labels, dtype=np.int64)
    sessions = np.array(sessions)
    subjects = np.array(subjects)
    file_ids = np.array(file_ids, dtype=np.int32)
    win_starts = np.array(win_starts, dtype=np.int32)
    win_ends = np.array(win_ends, dtype=np.int32)
    file_lengths = np.array(file_lengths, dtype=np.int32)
    feature_names = np.array(get_feature_names())

    out_npz = os.path.join(FOLDER, "prepared_dataset.npz")
    np.savez(
        out_npz,
        X_windows=X_windows,
        X_features=X_features,
        y=y_labels,
        class_names=np.array(ACTIVITIES),
        sessions=sessions,
        subjects=subjects,
        file_ids=file_ids,
        win_starts=win_starts,
        win_ends=win_ends,
        file_lengths=file_lengths,
        active_indices=active_indices,
        feature_names=feature_names,
    )

    # Class & session balance summary
    print(f"\n=== Prepared Dataset Summary ===")
    print(f"X_windows shape : {X_windows.shape} (N, window={WINDOW_SIZE}, subcarriers={len(active_indices)}, channels=2)")
    print(f"X_features shape: {X_features.shape}")
    class_counts = Counter(int(v) for v in y_labels)
    for idx, name in enumerate(ACTIVITIES):
        ses_breakdown = Counter(sessions[y_labels == idx].tolist())
        print(f"  {name:8s}: {class_counts[idx]:3d} windows | sessions={dict(sorted(ses_breakdown.items()))}")

    doc_summary = {
        "target_mac": TARGET_MAC,
        "target_csi_length": TARGET_CSI_LENGTH,
        "sessions_included": sorted(TARGET_SESSIONS) if TARGET_SESSIONS else "ALL",
        "window_size": WINDOW_SIZE,
        "step_size": STEP_SIZE,
        "active_subcarriers": int(len(active_indices)),
        "total_windows": int(len(y_labels)),
        "n_features": int(X_features.shape[1]),
        "class_window_counts": {ACTIVITIES[k]: class_counts[k] for k in range(len(ACTIVITIES))},
        "files_included": [r["filename"] for r in recordings],
    }
    doc_path = os.path.join(FOLDER, "dataset_summary.json")
    with open(doc_path, "w", encoding="utf-8") as fp:
        json.dump(doc_summary, fp, indent=2)

    print(f"\nSaved dataset : {out_npz}")
    print(f"Saved metadata: {doc_path}")

    # Plot class & session balance chart
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(ACTIVITIES))
    width = 0.35
    ses_list = sorted(set(sessions.tolist()))
    for s_idx, ses in enumerate(ses_list):
        counts_s = [int(np.sum((y_labels == c) & (sessions == ses))) for c in range(len(ACTIVITIES))]
        offset = (s_idx - (len(ses_list) - 1) / 2.0) * width
        bars = ax.bar(x + offset, counts_s, width, label=f"Session {ses}")
        ax.bar_label(bars, padding=2)

    ax.set_xticks(x)
    ax.set_xticklabels([a.upper() for a in ACTIVITIES])
    ax.set_ylabel("Number of Sliding Windows")
    ax.set_title(f"Prepared Dataset Class Balance (W={WINDOW_SIZE}, Step={STEP_SIZE}, Total={len(y_labels)})")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    out_png = os.path.join(FOLDER, "Dataset_Overview.png")
    plt.savefig(out_png)
    plt.show()


if __name__ == "__main__":
    main()
