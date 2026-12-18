import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Wi-Fi CSI-Based Human Activity Recognition: Literature Survey & Comparative Analysis</title>
<style>
@page {
    size: A4 landscape;
    margin: 10mm 12mm 12mm 12mm;
    @bottom-right {
        content: "Page " counter(page) " of " counter(pages);
        font-family: 'Times New Roman', serif;
        font-size: 8.5pt;
        color: #555;
    }
    @bottom-left {
        content: "Thesis Literature Survey: Wi-Fi CSI-Based Human Activity Recognition";
        font-family: 'Times New Roman', serif;
        font-size: 8.5pt;
        color: #555;
    }
}

body {
    font-family: 'Times New Roman', 'Cambria', Georgia, serif;
    font-size: 8.6pt;
    line-height: 1.35;
    color: #111827;
    background-color: #ffffff;
    margin: 0;
    padding: 0;
}

.header-container {
    text-align: center;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 2px solid #0d233a;
}

.doc-title {
    font-size: 15pt;
    font-weight: bold;
    color: #0d233a;
    margin: 0 0 3px 0;
    letter-spacing: 0.3px;
    text-transform: uppercase;
    font-family: 'Segoe UI', Arial, sans-serif;
}

.doc-subtitle {
    font-size: 9.5pt;
    color: #374151;
    margin: 0;
    font-style: italic;
}

.table-wrapper {
    width: 100%;
    margin-bottom: 14px;
}

table {
    width: 100%;
    border-collapse: collapse;
    font-size: 8pt;
    line-height: 1.3;
}

thead {
    display: table-header-group;
}

tr {
    page-break-inside: avoid;
}

th {
    background-color: #0d233a;
    color: #ffffff;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-weight: 600;
    font-size: 8.2pt;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    padding: 6px 7px;
    border: 1px solid #0d233a;
    text-align: left;
    vertical-align: middle;
}

th.center, td.center {
    text-align: center;
}

td {
    border: 1px solid #cbd5e1;
    padding: 6px 7px;
    vertical-align: top;
}

tr:nth-child(even) td {
    background-color: #f8fafc;
}

.paper-title {
    font-weight: bold;
    color: #0f172a;
    font-size: 8.6pt;
    margin-bottom: 2px;
    font-family: 'Segoe UI', Arial, sans-serif;
}

.paper-authors {
    color: #4b5563;
    font-size: 7.8pt;
    margin-bottom: 3px;
}

.paper-venue {
    display: inline-block;
    background-color: #e0f2fe;
    color: #0369a1;
    font-weight: 600;
    font-size: 7.5pt;
    padding: 1px 4px;
    border-radius: 3px;
    border: 1px solid #bae6fd;
}

ul {
    margin: 0;
    padding-left: 13px;
}

li {
    margin-bottom: 2px;
}

li:last-child {
    margin-bottom: 0;
}

.badge-model {
    font-family: 'Consolas', monospace;
    font-size: 7.6pt;
    background-color: #f1f5f9;
    color: #0f172a;
    padding: 1px 3px;
    border-radius: 2px;
    border: 1px solid #e2e8f0;
}

.highlight-gap {
    color: #991b1b;
    font-weight: 600;
}

.highlight-scope {
    color: #065f46;
    font-weight: 600;
}

/* Strategic synthesis box */
.synthesis-section {
    page-break-before: always;
    margin-top: 10px;
}

.sec-title {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11.5pt;
    font-weight: bold;
    color: #0d233a;
    border-bottom: 1.5px solid #0d233a;
    padding-bottom: 3px;
    margin-top: 0;
    margin-bottom: 10px;
    text-transform: uppercase;
}

.grid-2 {
    display: flex;
    gap: 14px;
}

.card {
    flex: 1;
    background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 10px 12px;
}

.card-title {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 9.5pt;
    font-weight: bold;
    color: #1e3a8a;
    margin-top: 0;
    margin-bottom: 6px;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 3px;
}

.card-content {
    font-size: 8.2pt;
    line-height: 1.35;
    color: #334155;
    text-align: justify;
}
</style>
</head>
<body>

<div class="header-container">
    <div class="doc-title">Wi-Fi CSI-Based Human Activity Recognition (HAR)</div>
    <div class="doc-subtitle">Literature Survey & Comparative Technical Analysis Matrix (2019 – 2026)</div>
</div>

<div class="table-wrapper">
<table>
    <thead>
        <tr>
            <th class="center" style="width: 3%;">#</th>
            <th style="width: 17%;">Paper Title, Authors & Venue</th>
            <th class="center" style="width: 4%;">Year</th>
            <th style="width: 20%;">Proposed Work & Core Methodology</th>
            <th style="width: 18%;">Models & Signal Processing Pipeline</th>
            <th style="width: 19%;">Research Gaps & Technical Limitations</th>
            <th style="width: 19%;">Future Scope & Open Challenges</th>
        </tr>
    </thead>
    <tbody>
        <!-- Paper 1 -->
        <tr>
            <td class="center"><strong>1</strong></td>
            <td>
                <div class="paper-title">WiFi CSI Based Passive Human Activity Recognition Using Attention Based BLSTM</div>
                <div class="paper-authors">Z. Chen, L. Zhang, C. Jiang, Z. Cao, W. Cui</div>
                <span class="paper-venue">IEEE Trans. Mobile Comput. (TMC)</span>
            </td>
            <td class="center">2019</td>
            <td>
                <ul>
                    <li>Passive device-free indoor HAR utilizing sequential subcarrier amplitude time series.</li>
                    <li>Integrates a <strong>soft temporal attention mechanism</strong> over bidirectional recurrence to weight informative micro-motion phases (e.g., impact phase of falling).</li>
                    <li>Evaluates 6 gross activities across 6 subjects in two distinct rooms.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Butterworth Low-Pass</span> ($f_c \approx 40$ Hz)</li>
                    <li><span class="badge-model">Z-score Normalization</span> over sliding windows</li>
                    <li><span class="badge-model">Bidirectional LSTM (BLSTM)</span></li>
                    <li><span class="badge-model">Soft Temporal Attention Layer</span></li>
                    <li><span class="badge-model">Softmax Classifier</span> (Cross-Entropy Loss)</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Phase Discarded:</span> Completely ignores CSI phase due to unsanitized CFO/STO phase jumps.</li>
                    <li><span class="highlight-gap">Zero Domain Invariance:</span> Accuracy plummets by &gt;28% when tested across rooms without retraining.</li>
                    <li><span class="highlight-gap">High Latency:</span> Bidirectional recurrence requires buffering entire temporal sequences before inference.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Phase Sanitization:</span> Incorporating linear unwrapping, differential phase, or CSI Ratio to capture Doppler phases.</li>
                    <li><span class="highlight-scope">Unsupervised Domain Adaptation:</span> Aligning feature distributions across rooms and subjects.</li>
                    <li><span class="highlight-scope">Edge Quantization:</span> Compressing BLSTM parameters for low-latency microcontroller deployment.</li>
                </ul>
            </td>
        </tr>

        <!-- Paper 2 -->
        <tr>
            <td class="center"><strong>2</strong></td>
            <td>
                <div class="paper-title">Efficient and Robust Wi-Fi-Based Human Activity Recognition via Edge Computing and Unsupervised Transfer Learning</div>
                <div class="paper-authors">D. Li, Z. Xie, T. Hou, G. Meng (MobileEdgeHAR)</div>
                <span class="paper-venue">IEEE Internet of Things J. (IoT-J)</span>
            </td>
            <td class="center">2021</td>
            <td>
                <ul>
                    <li>Distributed Edge-Cloud sensing architecture splitting preprocessing/inference and adaptation.</li>
                    <li>Edge node (Raspberry Pi) runs PCA compression and compact 1D-CNN inference (&lt;25 ms latency).</li>
                    <li>Cloud server performs unsupervised domain transfer across environments and orientations.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Butterworth Filter</span> ($f_c = 50$ Hz)</li>
                    <li><span class="badge-model">PCA</span> (Reduces subcarrier dim by &gt;60%)</li>
                    <li><span class="badge-model">Lightweight 1D-CNN</span> (&lt;150K parameters)</li>
                    <li><span class="badge-model">Joint Distribution Adaptation (JDA)</span></li>
                    <li><span class="badge-model">Maximum Mean Discrepancy (MMD)</span></li>
                    <li><span class="badge-model">Iterative Target Pseudo-Labeling</span></li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Pseudo-Label Drift:</span> Inaccurate initial target predictions cause negative transfer during conditional MMD alignment.</li>
                    <li><span class="highlight-gap">Cloud Offloading Overhead:</span> JDA generalized eigenvalue solving cannot run standalone on edge nodes.</li>
                    <li><span class="highlight-gap">Amplitude Only:</span> Ignores phase rotation.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Autonomous On-Device Adaptation:</span> Self-supervised test-time adaptation executing entirely on edge microprocessors.</li>
                    <li><span class="highlight-scope">Multi-Source Generalization:</span> Aggregating multiple source environments to bound target risk.</li>
                    <li><span class="highlight-scope">Lightweight Phase Ratio:</span> Integrating antenna phase differences on edge.</li>
                </ul>
            </td>
        </tr>

        <!-- Paper 3 -->
        <tr>
            <td class="center"><strong>3</strong></td>
            <td>
                <div class="paper-title">Cross-Domain Wi-Fi-Based Human Activity Recognition Using Joint Domain Adaptation and Metric Learning</div>
                <div class="paper-authors">X. Wang, J. Ye, Y. Wang, S. Sun (JMM-HAR)</div>
                <span class="paper-venue">IEEE Internet of Things J. (IoT-J)</span>
            </td>
            <td class="center">2024</td>
            <td>
                <ul>
                    <li>Unifies Multiple Kernel MMD (MK-MMD) with Supervised Contrastive Metric Learning.</li>
                    <li>Simultaneously minimizes cross-domain distribution divergence and maximizes inter-class boundary margins.</li>
                    <li>Tackles intra-class feature dispersion and target boundary collision across 3 environments.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Hampel Outlier Filter</span></li>
                    <li><span class="badge-model">Subcarrier Amplitude Ratio</span> (Inter-antenna)</li>
                    <li><span class="badge-model">1D-ResNet Deep Backbone</span></li>
                    <li><span class="badge-model">Multi-Kernel MMD (MK-MMD)</span> on features & logits</li>
                    <li><span class="badge-model">Supervised Contrastive Center Loss</span></li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Pseudo-Label Vulnerability:</span> Metric class centers are susceptible to noisy target pseudo-labels in early epochs.</li>
                    <li><span class="highlight-gap">Batch Dependency:</span> Requires a full target calibration batch; incapable of single-packet online adaptation.</li>
                    <li><span class="highlight-gap">No Physical Modeling:</span> Treats signals as statistical matrices without kinematic modeling.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Self-Supervised Contrastive Pretraining:</span> SimCLR/MoCo-style representation learning on raw RF before adaptation.</li>
                    <li><span class="highlight-scope">Open-Set Domain Adaptation:</span> Identifying and isolating unobserved or novel activity classes in target domains.</li>
                    <li><span class="highlight-scope">Streaming Test-Time Adaptation (TTA):</span> Online single-packet adaptation.</li>
                </ul>
            </td>
        </tr>

        <!-- Paper 4 -->
        <tr>
            <td class="center"><strong>4</strong></td>
            <td>
                <div class="paper-title">Environment-Robust WiFi-Based Human Activity Recognition Using Enhanced CSI and Deep Learning</div>
                <div class="paper-authors">Z. Shi, Q. Cheng, J. A. Zhang, R. Y. D. Xu (AFEE-MatNet)</div>
                <span class="paper-venue">IEEE Internet of Things J. (IoT-J)</span>
            </td>
            <td class="center">2022</td>
            <td>
                <ul>
                    <li>Zero-shot cross-environment robustness without model retraining or target calibration.</li>
                    <li>Constructs Pearson Correlation Coefficient (PCC) matrices across subcarriers to capture dynamic scattering while canceling static background reflections.</li>
                    <li>AFEE pipeline for packet jitter and peak preservation.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Linear Interpolation</span> (Jitter compensation)</li>
                    <li><span class="badge-model">Savitzky-Golay (SG) Filter</span></li>
                    <li><span class="badge-model">Dynamic Range Normalization</span></li>
                    <li><span class="badge-model">Pearson Correlation Topology Matrix</span> ($K \times K$)</li>
                    <li><span class="badge-model">2D MatNet (CNN + Spatial Attention)</span></li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Temporal Sequence Collapse:</span> Aggregating time windows into a correlation matrix destroys the sequential progression of velocities.</li>
                    <li><span class="highlight-gap">Fine-Grained Gesture Limitation:</span> Underperforms on subtle micro-gestures where sub-motion ordering is critical.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Spatio-Temporal Hybrid Networks:</span> 3D-CNN or Temporal Transformer over sliding dynamic PCC slices.</li>
                    <li><span class="highlight-scope">Multi-Band Fusion:</span> Fusing 2.4 GHz, 5 GHz, and 6 GHz (Wi-Fi 6E) PCC topologies for wideband spatial sensing.</li>
                    <li><span class="highlight-scope">Complex Phase Correlation:</span> Extending PCC to complex Hermitian covariance matrices.</li>
                </ul>
            </td>
        </tr>

        <!-- Paper 5 -->
        <tr>
            <td class="center"><strong>5</strong></td>
            <td>
                <div class="paper-title">Multimodal CSI-Based Human Activity Recognition Using GANs</div>
                <div class="paper-authors">D. Wang, J. Yang, W. Cui, L. Xie, S. Sun (MCBAR)</div>
                <span class="paper-venue">IEEE Internet of Things J. (IoT-J)</span>
            </td>
            <td class="center">2021</td>
            <td>
                <ul>
                    <li>Decomposes CSI into human kinematics, static room multipath, and non-stationary dynamic bystander interference.</li>
                    <li>Boosting Generator synthesizes rare activity classes with marginal entropy to combat mode collapse.</li>
                    <li>Translation Generator models dynamic environmental noise with cycle-consistency constraints.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Boosting Generator ($G_B$)</span></li>
                    <li><span class="badge-model">Shannon Entropy Marginal Loss</span></li>
                    <li><span class="badge-model">Translation Generator ($G_T$)</span></li>
                    <li><span class="badge-model">Cycle-Consistency Loss ($\mathcal{L}_{\text{cyc}}$)</span></li>
                    <li><span class="badge-model">Multi-Task CNN Classifier</span> ($(n+1)k+1$ categories)</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Training Instability:</span> Minimax optimization in multi-generator GANs suffers from gradient explosion and mode collapse.</li>
                    <li><span class="highlight-gap">Massive Computational Footprint:</span> Extremely heavy resource demands; unviable for embedded edge platforms.</li>
                    <li><span class="highlight-gap">Hallucination Risk:</span> Cannot synthesize true physical wave paths absent in source data.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Conditional Latent Diffusion Models (LDMs):</span> Replacing unstable GANs with diffusion processes to iteratively denoise bystander clutter.</li>
                    <li><span class="highlight-scope">Multi-User Disentanglement:</span> Blind source separation isolating the primary subject from bystander reflections.</li>
                    <li><span class="highlight-scope">Zero-Shot Generative Transfer:</span> Cross-room translation without target training samples.</li>
                </ul>
            </td>
        </tr>

        <!-- Paper 6 -->
        <tr>
            <td class="center"><strong>6</strong></td>
            <td>
                <div class="paper-title">WiFi CSI-Based Human Activity Recognition Using Deep Recurrent Neural Network</div>
                <div class="paper-authors">J. Ding, Y. Wang (HARNN)</div>
                <span class="paper-venue">IEEE Access</span>
            </td>
            <td class="center">2019</td>
            <td>
                <ul>
                    <li>Dual-level decision tree for robust human activity segmentation and false-alarm suppression.</li>
                    <li>Wavelet multiresolution denoising to isolate human Doppler frequencies (1 Hz – 60 Hz).</li>
                    <li>Dual feature extraction (Channel Power Variation + Time-Frequency Analysis) evaluated across 1 to 5 distributed receivers.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Two-Level Decision Tree</span> (Variance + LMS Filter)</li>
                    <li><span class="badge-model">Discrete Wavelet Transform (DWT - db4)</span></li>
                    <li><span class="badge-model">Channel Power Variation (CPV - FFT)</span></li>
                    <li><span class="badge-model">Time-Frequency Analysis (TFA - STFT)</span></li>
                    <li><span class="badge-model">Stacked 2-Layer LSTM</span> (200 hidden units)</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Handcrafted Parameter Heuristics:</span> Fixed DWT decomposition levels and STFT window sizes require manual retuning across environments.</li>
                    <li><span class="highlight-gap">No Domain Adaptation:</span> Fails to generalize to uncalibrated rooms without collecting new labeled datasets.</li>
                    <li><span class="highlight-gap">Hardware Synchronization:</span> Managing 5 distributed receivers increases system complexity.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Learnable Wavelet Networks:</span> End-to-end differentiable time-frequency layers optimized jointly with classification.</li>
                    <li><span class="highlight-scope">Federated Distributed Sensing:</span> Multi-receiver cooperative learning preserving privacy across decentralized APs.</li>
                    <li><span class="highlight-scope">Attention-Guided Antenna Selection:</span> Dynamically pruning fading-impaired channels.</li>
                </ul>
            </td>
        </tr>

        <!-- Paper 7 -->
        <tr>
            <td class="center"><strong>7</strong></td>
            <td>
                <div class="paper-title">MORIC: CSI Delay-Doppler Decomposition for Robust Wi-Fi-based Human Activity Recognition</div>
                <div class="paper-authors">N. Hasanzadeh, S. Valaee</div>
                <span class="paper-venue">IEEE Trans. Pattern Anal. Mach. Intell. (TPAMI)</span>
            </td>
            <td class="center">2026</td>
            <td>
                <ul>
                    <li>Physics-grounded decomposition projecting CSI to multipath delay bins (1D virtual cameras) via subcarrier IDFT.</li>
                    <li>Extracts radial Doppler velocity profiles per delay bin via STFT peak tracking.</li>
                    <li>Permutation-invariant symmetric pooling across delay bins guarantees spatial and orientation invariance with 10-shot calibration (98.8%).</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="badge-model">Subcarrier IDFT</span> (Delay-space CIR)</li>
                    <li><span class="badge-model">STFT & PSD Dominant Peak Tracking</span> ($v_r$)</li>
                    <li><span class="badge-model">Hampel Filter & SNR Thresholding</span> (&le;2 dB)</li>
                    <li><span class="badge-model">MiniRocket 1D Random Kernels</span> ($D=1000$)</li>
                    <li><span class="badge-model">Shared 2-Layer MLP</span> ($D'=128$)</li>
                    <li><span class="badge-model">Permutation-Invariant Max-Pooling</span></li>
                    <li><span class="badge-model">Platt Scaling Logit Calibration</span></li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-gap">Bandwidth Resolution Barrier:</span> 20 MHz Wi-Fi yields coarse delay resolution ($\Delta \tau = 50$ ns $\approx 15$ m), collapsing multiple reflection paths into the same bin.</li>
                    <li><span class="highlight-gap">Firmware Lock-In:</span> Strictly reliant on Broadcom chips running Nexmon CSI patch.</li>
                    <li><span class="highlight-gap">Single-Velocity Assumption:</span> Assumes a single dominant velocity per delay bin, losing limb micro-Dopplers.</li>
                </ul>
            </td>
            <td>
                <ul>
                    <li><span class="highlight-scope">Super-Resolution Delay Estimation:</span> Implementing ESPRIT or Root-MUSIC algorithms to achieve sub-nanosecond delay resolution on 20/40 MHz bandwidths.</li>
                    <li><span class="highlight-scope">Wi-Fi 7 (802.11be) 320 MHz:</span> Ultra-wideband delay-Doppler 3D holographic human imaging.</li>
                    <li><span class="highlight-scope">Contrastive Kinematic Clustering:</span> Coupling delay-Doppler embeddings with contrastive metric learning.</li>
                </ul>
            </td>
        </tr>
    </tbody>
</table>
</div>

<div class="synthesis-section">
    <div class="sec-title">Strategic Synthesis & Novel Postgraduate Thesis Roadmap</div>
    <div class="grid-2">
        <div class="card">
            <div class="card-title">Key Open Research Gaps Identified Across Literature</div>
            <div class="card-content">
                <strong>1. Statistical vs. Physical Disconnect:</strong> State-of-the-art domain adaptation (e.g., JMM-HAR) treats CSI as arbitrary statistical matrices, whereas physical models (e.g., MORIC) rely on simple calibration heads without deep contrastive clustering.<br><br>
                <strong>2. The 20 MHz Bandwidth Resolution Barrier:</strong> Physical multipath delay resolution ($\Delta \tau = 1/B$) spans 15 meters at 20 MHz, causing multiple human limb reflections and wall reflections to blur into the same delay bin.<br><br>
                <strong>3. Bystander Interference Vulnerability:</strong> Moving bystanders introduce severe non-stationary phase and Doppler noise that degrades all existing classifiers unless computationally heavy, unstable GANs (MCBAR) are trained.
            </div>
        </div>
        <div class="card">
            <div class="card-title">Proposed Novel Thesis Contribution: CDD-Net Architecture</div>
            <div class="card-content">
                <strong>"Contrastive Delay-Doppler Network (CDD-Net) for Robust Wi-Fi Sensing"</strong><br><br>
                <strong>• Step 1 (Super-Resolved Physics Engine):</strong> Apply ESPRIT / Root-MUSIC algorithms across subcarriers to super-resolve delay bins down to sub-meter resolution on standard 20/40 MHz Wi-Fi.<br>
                <strong>• Step 2 (Doppler Kinematics & Denoising):</strong> Extract time-resolved Doppler velocity vectors and filter bystander clutter via adaptive singular value thresholding.<br>
                <strong>• Step 3 (Deep Contrastive Invariance):</strong> Pass velocity profiles through Rocket/1D-CNN encoders and order-invariant symmetric pooling, trained with a unified loss combining <em>Cross-Entropy</em>, <em>Supervised Contrastive Center Loss</em>, and <em>Multi-Kernel MMD</em>.<br>
                <strong>• Thesis Outcome:</strong> Delivers true zero-shot cross-room, cross-user, and bystander-resilient HAR with real-time edge execution.
            </div>
        </div>
    </div>
</div>

</body>
</html>
"""

html_path = r'D:\Study Materials DU\Thesis\HAR\WiFi_CSI_HAR_Literature_Survey_Table.html'
pdf_path = r'D:\Study Materials DU\Thesis\HAR\WiFi_CSI_HAR_Literature_Survey_Table.pdf'

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Written HTML to: {html_path} ({os.path.getsize(html_path)} bytes)")

chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
cmd = [
    chrome_path,
    '--headless=new',
    '--no-sandbox',
    '--disable-gpu',
    f'--print-to-pdf={pdf_path}',
    '--no-pdf-header-footer',
    html_path
]

print("Compiling PDF with Chrome...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Return code:", res.returncode)
if os.path.exists(pdf_path):
    print(f"SUCCESS: PDF created at {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
else:
    print("FAILED to create PDF.")
    print("STDOUT:", res.stdout)
    print("STDERR:", res.stderr)

