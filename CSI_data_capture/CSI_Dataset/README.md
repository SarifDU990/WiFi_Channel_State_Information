# Wi-Fi CSI Human Activity Recognition (ESP32-WROOM-32)

End-to-end Wi-Fi Channel State Information (CSI) capture, visualization, preprocessing, dataset preparation, and machine learning evaluation pipeline for **device-free Human Activity Recognition (HAR)** using an **ESP32-WROOM-32**.

---

## 1. Hardware & Network Setup

| Component | Details |
|---|---|
| **Receiver (RX)** | ESP32-WROOM-32 (Promiscuous + CSI Callback mode, `COM6`, `921600` baud) |
| **Home Wi-Fi (Channel 10)** | SSID: `Sharif....`, Router MAC: `5C:E9:31:E4:A0:B4` (`192.168.0.1`) |
| **Mobile Transmitter (TX)** | Smartphone on 2.4 GHz (`CA:32:FD:64:4B:C1`, `csi_length = 384`, steady ICMP ping via Termux) |
| **Laptop Wi-Fi** | Realtek 8821CE (`4A:24:64:A0:E3:E8`) |
| **Python Environment** | Python `3.11.9` (`pyserial`, `numpy`, `scipy`, `matplotlib`, `scikit-learn`) |

---

## 2. Project Structure

```text
CSI_Dataset/
├── csi_data.py                          # Raw passive CSI serial logger -> CSV
├── csi_collect.py                       # Controlled labelled CSI recorder (activity, subject, session)
├── mobile_tx_server.py                  # Optional local HTTP traffic server for mobile browser TX
├── csi_visualization.py                 # Amplitude, heatmap, and sanitized phase visualizations
├── csi_preprocessing.py                 # Null removal, linear phase sanitization, per-block AGC norm, Hampel + SavGol
├── csi_dataset_prep.py                  # Multi-session dataset builder, sliding windows & 84 features -> .npz
├── csi_train_models.py                  # ML/NN model training, zero-leakage split & cross-session evaluation
│
├── labelled_dataset/                    # Labelled CSV recordings grouped by activity
│   ├── empty/
│   ├── walking/
│   ├── sitting/
│   └── standing/
│
├── prepared_dataset.npz                 # Prepared windows (367, 16, 166, 2) + feature matrix (367, 84)
├── dataset_summary.json                 # Dataset metadata & class counts
├── model_evaluation_results.json        # Saved evaluation metrics & confusion matrices
│
└── *.png                                # Generated diagnostic, preprocessing, and evaluation plots
```

---

## 3. Pipeline & How to Run

### Step 1 — Raw CSI Capture (`csi_data.py`)
Captures raw Wi-Fi CSI packets from `COM6` (`921600` baud) into timestamped 8-column CSV files (`sequence`, `timestamp_us`, `rssi`, `channel`, `mac`, `csi_length`, `first_word_invalid`, `raw_bytes`).

```powershell
python csi_data.py
```

### Step 2 — Controlled Labelled Activity Capture (`csi_collect.py`)
Records timed, labelled CSI sessions filtered by target TX MAC and `csi_length`, with an optional countdown (`--prep`) and built-in ICMP traffic generator (`--hz`).

When using a **Mobile Phone as TX** (placed 2–3 m from the ESP32 on 2.4 GHz Wi-Fi, running Termux steady ping `for i in 1 2 3 4 5; do ping -i 0.2 192.168.0.1 > /dev/null & done; ping -i 0.2 192.168.0.1`):

```powershell
python csi_collect.py --activity empty    --mac CA:32:FD:64:4B:C1 --length 384 --hz 0 --subject S01 --session 5 --duration 30
python csi_collect.py --activity walking  --mac CA:32:FD:64:4B:C1 --length 384 --hz 0 --subject S01 --session 5 --duration 30
python csi_collect.py --activity sitting  --mac CA:32:FD:64:4B:C1 --length 384 --hz 0 --subject S01 --session 5 --duration 30
python csi_collect.py --activity standing --mac CA:32:FD:64:4B:C1 --length 384 --hz 0 --subject S01 --session 5 --duration 30
```

### Step 3 — Baseline CSI Visualization (`csi_visualization.py`)
Extracts complex `(Imag, Real)` CSI samples (dropping the first 4 bytes when `first_word_invalid == 1`) and plots:
- `CSI_Magnitude_vs_Sample.png` — Single-packet subcarrier profile
- `CSI_Magnitude_vs_Time.png` — Mean magnitude over time
- `CSI_Amplitude_Heatmap.png` — Multi-packet heatmap & active subcarrier curves
- `CSI_Phase_Analysis.png` — Raw wrapped vs. linear-sanitized phase

```powershell
python csi_visualization.py
```

### Step 4 — CSI Preprocessing (`csi_preprocessing.py`)
Applies the full signal-cleaning pipeline and exports `<csv_stem>_preprocessed.npz` + `CSI_Preprocessing_Comparison.png`:
1. Drop invalid leading 4 bytes (`first_word_invalid == 1`) and filter by target MAC & `csi_length`.
2. Remove zero/near-zero guard & DC null subcarriers (`mean magnitude <= 2.0`).
3. **Linear Phase Sanitization:** Unwrap phase along contiguous active LTF segments and remove linear CFO/SFO drift via least-squares fit.
4. **Per-Block AGC Normalization:** Normalize each LTF block separately per packet by its block mean to eliminate ESP32 AGC/MCS gain jumps.
5. **Outlier Removal & Denoising:** Temporal Hampel filter (`window=7, 3σ`) followed by Savitzky-Golay smoothing (`window=7, polyorder=2`).

```powershell
python csi_preprocessing.py
```

### Step 5 — Dataset Preparation & Feature Extraction (`csi_dataset_prep.py`)
Automatically scans `labelled_dataset/`, filters clean recordings (`CA:32:FD:64:4B:C1`, `csi_length=384`, `>= 80` packets), aligns common active subcarriers (`166 / 190`), runs preprocessing, and slices each recording into sliding windows (`WINDOW_SIZE = 16`, `STEP_SIZE = 4`).

```powershell
python csi_dataset_prep.py
```

**Current Prepared Dataset (`ses3` + `ses4`, 30s recordings per class):**
- `X_windows`: `(367, 16, 166, 2)` (Amplitude + Sanitized Phase channels, ready for CNN/LSTM)
- `X_features`: `(367, 84)` (Temporal dynamics, spectral AC power ratio, PCA variance ratio, and 12-band amplitude/phase statistics)
- **Class Balance (`367` total windows):**
  - `empty`: `103` windows (`ses3`: `30`, `ses4`: `73`)
  - `walking`: `93` windows (`ses3`: `31`, `ses4`: `62`)
  - `sitting`: `93` windows (`ses3`: `53`, `ses4`: `40`)
  - `standing`: `78` windows (`ses3`: `40`, `ses4`: `38`)

### Step 6 — Model Training & Evaluation (`csi_train_models.py`)
Trains and evaluates 4 baseline models (`Random Forest`, `Gradient Boosting`, `SVM (RBF)`, `MLP Neural Net`) using:
- **Evaluation A (Zero-Leakage Chronological Within-Session Split):** First `70%` of packets in each recording for training, last `30%` for testing (no overlapping packets between splits).
- **Evaluation B (Cross-Session Split):** Train on `ses3` → Test on `ses4`, and vice versa.

```powershell
python csi_train_models.py
```

---

## 4. Current Experimental Results

### Evaluation A — Within-Session Chronological Split (`Train = 248`, `Test = 88`)

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 | Inference Latency |
|---|---|---|---|---|---|
| **Random Forest** | **98.86%** | **98.68%** | **98.86%** | **98.74%** | `0.279 ms/win` |
| **Gradient Boosting** | 96.59% | 97.12% | 96.59% | 96.64% | `0.030 ms/win` |
| **SVM (RBF)** | 95.45% | 95.47% | 95.55% | 95.26% | `0.050 ms/win` |
| **MLP Neural Net** | 92.05% | 93.00% | 92.19% | 91.69% | `0.017 ms/win` |

- Top predictive features include both **sanitized phase** (`phase_band7_std`, `phase_band6_mean`, `phase_band8_std`) and **normalized amplitude** (`amp_band11_mean`, `amp_band8_mean`, `amp_band5_mean`).

### Evaluation B — Cross-Session Split (`ses3 ↔ ses4`)
- Cross-session mean accuracy is currently **`17.1% – 22.7%`** (`Gradient Boosting` on `Dynamic_34_Features`: `22.7%`).
- **Observed Cause (Domain Shift):** Transmitter placement and average RSSI shifted between `ses3` (`-75` to `-72 dBm`) and `ses4` (`-69` to `-66 dBm`), altering the static multipath subcarrier baseline. Addressing this via fixed TX–RX markers across more sessions and per-session baseline subtraction is a key next research step.

---

## 5. Key Generated Figures

- [CSI_Magnitude_vs_Sample.png](CSI_Magnitude_vs_Sample.png) & [CSI_Magnitude_vs_Time.png](CSI_Magnitude_vs_Time.png)
- [CSI_Amplitude_Heatmap.png](CSI_Amplitude_Heatmap.png) & [CSI_Phase_Analysis.png](CSI_Phase_Analysis.png)
- [CSI_Preprocessing_Comparison.png](CSI_Preprocessing_Comparison.png)
- [CSI_Fixed_Empty_vs_Walking.png](CSI_Fixed_Empty_vs_Walking.png)
- [CSI_Session3_4Class_Comparison.png](CSI_Session3_4Class_Comparison.png) & [CSI_Session4_4Class_Comparison.png](CSI_Session4_4Class_Comparison.png)
- [CSI_Session4_Amp_Phase_Time.png](CSI_Session4_Amp_Phase_Time.png)
- [Dataset_Overview.png](Dataset_Overview.png)
- [Model_Evaluation_Results.png](Model_Evaluation_Results.png)

---

## 6. Progress & Remaining Roadmap

### Completed
- [x] ESP32-WROOM-32 CSI acquisition & serial CSV logging (`csi_data.py`)
- [x] Controlled labelled recording with Mobile TX & target MAC/length filtering (`csi_collect.py`)
- [x] Amplitude & Sanitized Phase visualization (`csi_visualization.py`)
- [x] CSI preprocessing pipeline (`csi_preprocessing.py`)
- [x] Sliding-window dataset preparation & feature extraction (`csi_dataset_prep.py`)
- [x] Baseline ML & MLP evaluation (`csi_train_models.py`)

### Remaining
- [ ] Collect additional fixed-position sessions (`ses5`, `ses6`) and multi-subject data (`S02`)
- [ ] Improve cross-session generalization (per-session baseline subtraction, domain-invariant features, hyperparameter tuning)
- [ ] Add deep learning baselines (1D-CNN / LSTM on `X_windows`)
- [ ] Ablation study (Amplitude-only vs. Phase-only vs. Combined) & literature comparison
- [ ] Thesis & IEEE paper writing
