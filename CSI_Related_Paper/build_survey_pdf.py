import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Comprehensive Survey on Wi-Fi CSI Sensing, HAR, and Physical-Layer Intelligence</title>
<style>
  @page {
    size: A4;
    margin: 18mm 16mm 18mm 16mm;
    @bottom-right {
      content: "Page " counter(page);
      font-size: 8pt;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      color: #64748b;
    }
  }
  
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #1e293b;
    line-height: 1.55;
    font-size: 10pt;
    margin: 0;
    padding: 0;
  }

  h1, h2, h3, h4 {
    color: #0f172a;
    font-weight: 700;
  }

  h1 {
    font-size: 20pt;
    line-height: 1.25;
    margin-bottom: 4px;
    color: #1e3a8a;
  }

  .subtitle {
    font-size: 11.5pt;
    color: #475569;
    margin-bottom: 18px;
    font-weight: 500;
  }

  .meta-banner {
    background-color: #f1f5f9;
    border-left: 4px solid #2563eb;
    padding: 10px 14px;
    font-size: 9.5pt;
    margin-bottom: 22px;
    border-radius: 0 4px 4px 0;
    line-height: 1.6;
  }

  h2 {
    font-size: 13pt;
    border-bottom: 1.5px solid #2563eb;
    padding-bottom: 4px;
    margin-top: 20px;
    margin-bottom: 10px;
    page-break-after: avoid;
    color: #1e3a8a;
  }

  h3 {
    font-size: 10.5pt;
    margin-top: 14px;
    margin-bottom: 6px;
    color: #1e293b;
    page-break-after: avoid;
  }

  p {
    margin-top: 0;
    margin-bottom: 8px;
    text-align: justify;
  }

  table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 8px;
    margin-bottom: 14px;
    font-size: 8pt;
    page-break-inside: auto;
  }

  tr {
    page-break-inside: avoid;
    page-break-after: auto;
  }

  th {
    background-color: #1e3a8a;
    color: #ffffff;
    font-weight: 600;
    text-align: left;
    padding: 6px 8px;
    border: 1px solid #1e3a8a;
  }

  td {
    padding: 5px 8px;
    border: 1px solid #cbd5e1;
    vertical-align: top;
  }

  tbody tr:nth-child(even) {
    background-color: #f8fafc;
  }

  .badge {
    display: inline-block;
    padding: 2px 5px;
    font-size: 7pt;
    font-weight: 600;
    border-radius: 3px;
    white-space: nowrap;
  }
  .badge-sensing { background-color: #dbeafe; color: #1e40af; }
  .badge-telecom { background-color: #fef3c7; color: #92400e; }
  .badge-edge { background-color: #dcfce7; color: #166534; }

  .callout {
    background-color: #eff6ff;
    border-left: 3.5px solid #3b82f6;
    padding: 8px 12px;
    margin: 10px 0;
    font-size: 9pt;
    border-radius: 0 4px 4px 0;
    page-break-inside: avoid;
  }

  .formula-box {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 8px 12px;
    margin: 8px 0;
    border-radius: 4px;
    font-family: "Cambria Math", "Times New Roman", serif;
    font-size: 11pt;
    text-align: center;
    page-break-inside: avoid;
    color: #0f172a;
  }

  ul, ol {
    margin-top: 0;
    margin-bottom: 8px;
    padding-left: 18px;
  }

  li {
    margin-bottom: 3px;
  }

  .page-break {
    page-break-after: always;
  }

  .paper-card {
    border: 1px solid #e2e8f0;
    border-radius: 5px;
    padding: 9px 12px;
    margin-bottom: 10px;
    background-color: #ffffff;
    page-break-inside: avoid;
  }

  .paper-title {
    font-size: 10pt;
    font-weight: bold;
    color: #1e3a8a;
    margin-bottom: 2px;
  }

  .paper-meta {
    font-size: 8.5pt;
    color: #64748b;
    margin-bottom: 5px;
  }

  code {
    font-family: Consolas, monospace;
    font-size: 8.5pt;
    background-color: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
  }
</style>
</head>
<body>

<!-- COVER / HEADER -->
<h1>Wi-Fi CSI Sensing, Human Activity Recognition, and Physical-Layer Intelligence</h1>
<div class="subtitle">A Comprehensive Theoretical &amp; Empirical Survey of 16 Foundation Papers</div>

<div class="meta-banner">
  <strong>Research Context:</strong> Undergraduate Thesis Reference Survey &amp; Implementation Blueprint<br>
  <strong>Department:</strong> Department of Computer Science and Engineering (CSEDU), University of Dhaka<br>
  <strong>Scope:</strong> Signal Processing, Denoising, Deep Learning Architectures, and Embedded Edge AI on ESP32<br>
  <strong>Date of Compilation:</strong> November 2026
</div>

<!-- SECTION 1 -->
<h2>1. Executive Summary &amp; Master Comparative Taxonomy</h2>
<p>
Channel State Information (CSI) extracted from commercial Wi-Fi chipsets and software-defined radios captures physical-layer propagation characteristics (multipath fading, attenuation, Doppler shifts) across individual subcarrier frequencies and antenna pairs. This survey synthesizes 16 key manuscripts spanning: (1) <strong>Device-Free CSI Sensing &amp; Human Activity Recognition (HAR)</strong>, (2) <strong>Massive MIMO &amp; 5G/6G Physical-Layer Feedback &amp; Compression</strong>, and (3) <strong>Embedded TinyML / Edge Deployment on ESP32 Microcontrollers</strong>.
</p>

<table>
  <thead>
    <tr>
      <th style="width: 4%;">#</th>
      <th style="width: 25%;">Paper Title &amp; Authors</th>
      <th style="width: 12%;">Domain</th>
      <th style="width: 23%;">Core Methodology / Model</th>
      <th style="width: 18%;">Hardware &amp; Testbed</th>
      <th style="width: 18%;">Key Performance / Results</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td><strong>Review of CSI Sensing &amp; Recognition</strong><br>Sai et al. (<em>IEEE IoT-J</em>, 2026)</td>
      <td><span class="badge badge-sensing">CSI HAR Survey</span></td>
      <td>Taxonomy of denoising (Hampel, SG, Butterworth), phase unwrapping, CNN, LSTM, Transformers</td>
      <td>Intel 5300, Atheros, ESP32, Nexmon; Widar 3.0, WiAR, SignFi</td>
      <td>Exhaustive survey covering 100+ CSI sensing systems and open benchmarks</td>
    </tr>
    <tr>
      <td>2</td>
      <td><strong>Radio Image Features for HAR &amp; Loc.</strong><br>Gao et al. (<em>IEEE TVT</em>, 2017)</td>
      <td><span class="badge badge-sensing">CSI HAR &amp; Loc.</span></td>
      <td>STFT Doppler Spectrogram (Radio Image) + Butterworth Filter + SVM / ELM</td>
      <td>Intel 5300 NIC (30 subcarriers &times; 3 antennas = 90 streams)</td>
      <td><strong>&gt;96%</strong> HAR accuracy (6 activities); <strong>&lt;0.82 m</strong> indoor localization</td>
    </tr>
    <tr>
      <td>3</td>
      <td><strong>Liquid Temperature Prediction</strong><br>Fahad &amp; Bulut (<em>WoWMoM</em>, 2025)</td>
      <td><span class="badge badge-sensing">ESP32 Sensing</span></td>
      <td>Physics-Guided ML (PMLF): Newton’s Law of Cooling + PCA + XGBoost</td>
      <td>ESP32-WROOM-32 / NodeMCU-32S (52 OFDM subcarriers, 2.4 GHz)</td>
      <td><strong>0.86 &deg;C</strong> MAE, significantly outperforming purely data-driven ML</td>
    </tr>
    <tr>
      <td>4</td>
      <td><strong>DeepFi: CSI Indoor Fingerprinting</strong><br>Wang et al. (<em>IEEE TVT</em>, 2016)</td>
      <td><span class="badge badge-sensing">Positioning</span></td>
      <td>Deep Belief Network (DBN: 4-layer stacked RBMs via CD-1) + Online RBF Kernel</td>
      <td>Intel 5300 (3 antennas, 90 CSI subcarrier streams)</td>
      <td><strong>0.89 m</strong> median error (living room); <strong>1.45 m</strong> in complex laboratory</td>
    </tr>
    <tr>
      <td>5</td>
      <td><strong>Free Your CSI (Nexmon Tool)</strong><br>Gringoli et al. (<em>ACM WiNTECH</em>, 2019)</td>
      <td><span class="badge badge-sensing">CSI Tooling</span></td>
      <td>Broadcom/Cypress COTS firmware patching (BCM4339, BCM43455, BCM4366)</td>
      <td>Nexus 5/6P, Raspberry Pi 3B+/4B, Asus RT-AC86U (80 MHz, 242 subcarriers)</td>
      <td>Sub-microsecond CSI capture from commercial smart devices without SDRs</td>
    </tr>
    <tr>
      <td>6</td>
      <td><strong>NDR: Noise &amp; Dim. Reduction</strong><br>Sobehy et al. (2019)</td>
      <td><span class="badge badge-sensing">CSI Denoising</span></td>
      <td>Piece-wise polynomial regression across subcarriers (14&times; dim reduction) + 7-layer MLP</td>
      <td>Atheros AR9580 (56 subcarriers)</td>
      <td>Mean error <strong>0.58 m</strong> with 14&times; smaller feature representation</td>
    </tr>
    <tr>
      <td>7</td>
      <td><strong>ELM &amp; AdaBoost-Based Localization</strong><br>Yan et al. (<em>IEEE WCL</em>, 2021)</td>
      <td><span class="badge badge-sensing">Feature Fusion</span></td>
      <td>Multimodal fusion: RSSI + 9 statistical CSI features + AdaBoost-ELM ensemble</td>
      <td>COTS Wi-Fi AP &amp; Client (Intel 5300 / Atheros)</td>
      <td>Mean error <strong>0.84 m</strong> (25.6% improvement over single-feature ELM)</td>
    </tr>
    <tr>
      <td>8</td>
      <td><strong>WiLoc: Massive Measured Dataset</strong><br>Zhang et al. (<em>IEEE INFOCOM</em>, 2026)</td>
      <td><span class="badge badge-sensing">Large Dataset</span></td>
      <td>Spatial-frequency correlation analysis + ResNet / CNN regression positioning</td>
      <td>USRP X310 SDRs, 3,000 APs, 16 buildings, 30 streets (&gt;12M samples)</td>
      <td><strong>2.1 m</strong> campus-wide mean positioning error across diverse buildings</td>
    </tr>
    <tr>
      <td>9</td>
      <td><strong>Outdoor Massive MIMO Localization</strong><br>Decurninge et al. (<em>IEEE ISWCS</em>, 2018)</td>
      <td><span class="badge badge-telecom">Massive MIMO</span></td>
      <td>Normalized spatial sample covariance matrix + Extreme Learning Machine (ELM)</td>
      <td>Huawei 5G outdoor testbed (56 BS antennas, 10 MHz bandwidth)</td>
      <td>ELM ReLU mean error <strong>9.60 m</strong> (median 7.56 m) vs 3-NN <strong>8.16 m</strong></td>
    </tr>
    <tr>
      <td>10</td>
      <td><strong>EFNet: Wi-Fi CSI Feedback</strong><br>Qi et al. (<em>IEEE ISCEIC</em>, 2024)</td>
      <td><span class="badge badge-telecom">Wi-Fi Beamforming</span></td>
      <td>SVD beamforming compression + Channel Attention Refine Blocks (CARB)</td>
      <td>Intel 5300 (3&times;2) &amp; Openwifi SDR (2&times;1, 52 subcarriers, 2.4 GHz)</td>
      <td><strong>80.8%–87.2%</strong> overhead reduction, <strong>+30.7%</strong> net throughput gain</td>
    </tr>
    <tr>
      <td>11</td>
      <td><strong>Deep Learning for CSI Feedback (CsiNet)</strong><br>Wen et al. (<em>IEEE WCL</em>, 2018)</td>
      <td><span class="badge badge-telecom">CSI Compression</span></td>
      <td>2D-DFT angular-delay truncation + Convolutional autoencoder + RefineNet (residuals)</td>
      <td>COST 2100 indoor (5.3 GHz) &amp; outdoor (300 MHz), 32 antennas, 1024 subcarriers</td>
      <td>Substantially outperforms LASSO, TVAL3, BM3D-AMP; <strong>52&times;–163&times;</strong> faster</td>
    </tr>
    <tr>
      <td>12</td>
      <td><strong>Overview of DL Massive MIMO Feedback</strong><br>Guo et al. (<em>IEEE TCOMM</em>, 2022)</td>
      <td><span class="badge badge-telecom">MIMO Survey</span></td>
      <td>Architectural taxonomy: CRNet, TransNet, CsiFormer, TiLISTA-Joint, &mu;-law, pruning</td>
      <td>COST 2100, QuaDRiGa, DeepMIMO benchmarks</td>
      <td>Systematic analysis of 180+ physical-layer deep learning feedback models</td>
    </tr>
    <tr>
      <td>13</td>
      <td><strong>End-to-End DL for RIS CSI Feedback</strong><br>Alam et al. (<em>IEEE TMLCN</em>, 2026)</td>
      <td><span class="badge badge-telecom">RIS &amp; CSI</span></td>
      <td>E2E-CsiNet: DSRNet (super-resolution) + DCFNet (channel attention + dilated denoiser)</td>
      <td>DeepMIMO ray-tracing; 1,296 RIS elements with only 1.2% (16 active) pilot elements</td>
      <td><strong>2.45 dB</strong> NMSE gain over direct compression; 32% parameter reduction</td>
    </tr>
    <tr>
      <td>14</td>
      <td><strong>ML Codebook Design in 5G NR</strong><br>Dreifuerst &amp; Heath (<em>IEEE TWC</em>, 2024)</td>
      <td><span class="badge badge-telecom">5G NR Beamforming</span></td>
      <td>Beamspace-Codex (BSC): Multi-layer CNN with cosine distance loss for RSV codebooks</td>
      <td>QuaDRiGa 3D channel simulations (3.5 GHz, 32 antennas, 200 users)</td>
      <td><strong>2–3 dB</strong> RSRP improvement over traditional DFT codebooks</td>
    </tr>
    <tr>
      <td>15</td>
      <td><strong>CSI-4CAST: Channel Prediction</strong><br>Cheng et al. (<em>IEEE TMLCN</em>, 2026)</td>
      <td><span class="badge badge-telecom">CSI Forecasting</span></td>
      <td>2D-IDFT delay transform + CNN residual + ShuffleNet + Transformer + ACL layers</td>
      <td>COST 2100 &amp; QuaDRiGa dynamic MIMO channels</td>
      <td>Accurately overcomes CSI aging under user mobility up to 120 km/h</td>
    </tr>
    <tr>
      <td>16</td>
      <td><strong>CSI: Hybrid Deep Fake News Detection</strong><br>Ruchansky et al. (<em>ACM CIKM</em>, 2017)</td>
      <td><span class="badge badge-edge">Out-of-Scope</span></td>
      <td>Temporal LSTM + User score doc2vec + Integrate neural layer</td>
      <td>Twitter &amp; Weibo text/social graph datasets</td>
      <td><em>Note:</em> NLP paper acronym ("Capture, Score, Integrate"), not wireless CSI</td>
    </tr>
  </tbody>
</table>

<!-- SECTION 2 -->
<h2>2. Wi-Fi CSI Fundamentals &amp; Signal Propagation Physics</h2>
<p>
In modern IEEE 802.11n/ac/ax/be standards using Orthogonal Frequency Division Multiplexing (OFDM), the wireless channel between a transmitter and a receiver is modeled in the frequency domain as the Channel Frequency Response (CFR). For a given transmit-receive antenna pair at subcarrier frequency <i>f<sub>k</sub></i> and time <i>t</i>, the CSI value <i>H</i>(<i>f<sub>k</sub></i>, <i>t</i>) represents the superposition of <i>P</i> multipath components:
</p>

<div class="formula-box">
  <i>H</i>(<i>f<sub>k</sub></i>, <i>t</i>) = &sum;<sub><i>p</i>=1</sub><sup><i>P</i></sup> <i>a<sub>p</sub></i>(<i>t</i>) &middot; <i>e</i><sup>&minus;<i>j</i> 2&pi; <i>f<sub>k</sub></i> &tau;<sub><i>p</i></sub>(<i>t</i>)</sup> = |<i>H</i>(<i>f<sub>k</sub></i>, <i>t</i>)| &middot; <i>e</i><sup><i>j</i> &ang;<i>H</i>(<i>f<sub>k</sub></i>, <i>t</i>)</sup>
</div>

<p>
where <i>a<sub>p</sub></i>(<i>t</i>) denotes the complex attenuation factor and &tau;<sub><i>p</i></sub>(<i>t</i>) is the propagation delay of path <i>p</i>. Multipath components arrive from static environmental reflectors (walls, furniture) as well as dynamic human bodies.
</p>

<h3>2.1 Body Motion and the Doppler Frequency Shift</h3>
<p>
When an individual moves within the Fresnel zones of the Wi-Fi transceiver link, the path length <i>d</i>(<i>t</i>) of the human reflection changes dynamically with velocity <i>v</i>(<i>t</i>) and angle &theta;(<i>t</i>), inducing a Doppler Frequency Shift (<i>f<sub>D</sub></i>):
</p>

<div class="formula-box">
  <i>f<sub>D</sub></i>(<i>t</i>) = &minus; (1 / &lambda;) &middot; (<i>d</i> / <i>dt</i>) <i>d</i>(<i>t</i>) = (<i>v</i>(<i>t</i>) / &lambda;) &middot; cos &theta;(<i>t</i>)
</div>

<p>
At 2.4 GHz (&lambda; &approx; 12.5 cm) and 5.0 GHz (&lambda; &approx; 6.0 cm), typical torso and limb movements (0.2 to 2.5 m/s) produce characteristic Doppler frequency shifts between <strong>2 Hz and 40 Hz</strong>. These distinct time-frequency micro-Doppler signatures allow deep learning models to differentiate complex activities (e.g., walking, sitting down, standing up, falling, or jumping).
</p>

<h3>2.2 Sources of Hardware Phase Distortion</h3>
<p>
While the CSI amplitude |<i>H</i>(<i>f<sub>k</sub></i>, <i>t</i>)| reflects signal fading, the measured raw phase &phi;&#771;<sub><i>k</i></sub> is heavily corrupted by hardware imperfections across unsynchronized commercial radio oscillators:
</p>

<div class="formula-box">
  &phi;&#771;<sub><i>k</i></sub> = &phi;<sub><i>k</i></sub> &minus; 2&pi; (<i>k</i> / <i>N</i>) &middot; &delta;<sub>SFO</sub> + 2&pi; &Delta;<i>f</i><sub>CFO</sub> &middot; <i>t</i> + &beta;<sub>PBD</sub> + <i>Z</i><sub>noise</sub>
</div>

<ul>
  <li><strong>Sampling Frequency Offset (SFO, &delta;<sub>SFO</sub>):</strong> Caused by clock mismatch between ADC and DAC, producing a subcarrier-index-dependent phase slope.</li>
  <li><strong>Carrier Frequency Offset (CFO, &Delta;<i>f</i><sub>CFO</sub>):</strong> Caused by drift between local oscillator frequencies at TX and RX, producing a time-varying phase rotation.</li>
  <li><strong>Packet Boundary Delay (PBD, &beta;<sub>PBD</sub>):</strong> Caused by packet detection jitter in the baseband processor, producing an arbitrary constant phase offset for each received packet.</li>
</ul>

<!-- SECTION 3 -->
<h2>3. Signal Preprocessing, Denoising &amp; Sanitization Pipeline</h2>
<p>
Because raw CSI from commodity hardware (ESP32, Intel 5300, Atheros, Broadcom) contains non-negligible thermal noise and oscillator distortion, a multi-stage sanitization pipeline is mandatory before feature extraction:
</p>

<h3>3.1 Phase Sanitization: Linear Regression Unwrapping</h3>
<p>
To remove linear phase distortion across subcarriers, linear regression calibration (standardized by Gao et al. and Sai et al.) finds the line of best fit across unwrapped subcarrier indices:
</p>

<div class="formula-box">
  &phi;&#770;<sub><i>k</i></sub> = &phi;&#771;<sub><i>k</i></sub> &minus; <i>a</i> &middot; <i>k</i> &minus; <i>b</i>, &nbsp;&nbsp;&nbsp;&nbsp;
  where <i>a</i> = (&phi;&#771;<sub><i>K</i></sub> &minus; &phi;&#771;<sub>1</sub>) / (<i>k<sub>K</sub></i> &minus; <i>k</i><sub>1</sub>), &nbsp;&nbsp;&nbsp;&nbsp;
  <i>b</i> = (1 / <i>K</i>) &sum;<sub><i>i</i>=1</sub><sup><i>K</i></sup> &phi;&#771;<sub><i>i</i></sub>
</div>

<p>
This eliminates the unknown slope <i>a</i> and intercept <i>b</i>, leaving a calibrated, stable phase metric reflecting purely environmental variations.
</p>

<h3>3.2 Antenna Conjugate Multiplication</h3>
<p>
When multiple receiver antennas are available on a single network card or SoC, the cross-antenna product completely eliminates transmitter-dependent phase noise:
</p>

<div class="formula-box">
  <i>H</i><sub>conj</sub>(<i>f<sub>k</sub></i>, <i>t</i>) = <i>H</i><sub>1</sub>(<i>f<sub>k</sub></i>, <i>t</i>) &middot; <i>H</i><sub>2</sub><sup>*</sup>(<i>f<sub>k</sub></i>, <i>t</i>) = |<i>H</i><sub>1</sub>(<i>f<sub>k</sub></i>, <i>t</i>)| |<i>H</i><sub>2</sub>(<i>f<sub>k</sub></i>, <i>t</i>)| &middot; <i>e</i><sup><i>j</i>(&phi;<sub>1</sub>(<i>f<sub>k</sub></i>, <i>t</i>) &minus; &phi;<sub>2</sub>(<i>f<sub>k</sub></i>, <i>t</i>))</sup>
</div>

<p>
Because both receiver chains share the identical local oscillator, the offsets (&Delta;<i>f</i><sub>CFO</sub>, &delta;<sub>SFO</sub>, &beta;<sub>PBD</sub>) cancel out identically.
</p>

<h3>3.3 Amplitude Filtering &amp; Denoising Algorithms</h3>
<ul>
  <li><strong>Hampel Outlier Filter:</strong> A sliding window (<i>W</i> = 7) calculates the median and Median Absolute Deviation (MAD). Samples deviating by more than 3 &times; 1.4826 &times; MAD are flagged as hardware outliers and replaced by the local median.</li>
  <li><strong>Butterworth Bandpass Filter:</strong> A 3rd to 5th order Butterworth filter with cutoffs at [2 Hz, 20 Hz] removes high-frequency RF thermal noise and static DC components (wall reflections), isolating pure human dynamic reflections.</li>
  <li><strong>Savitzky-Golay &amp; Discrete Wavelet Transform (DWT):</strong> Fits local low-degree polynomials across time windows to smooth CSI envelopes while preserving sharp transient edges (such as sudden falls).</li>
</ul>

<h3>3.4 Dimensionality Reduction &amp; Feature Representations</h3>
<ul>
  <li><strong>Principal Component Analysis (PCA):</strong> Highly correlated adjacent OFDM subcarriers are projected onto orthogonal principal axes. Retaining the first 2–3 principal components captures &gt;85% of human motion variance while rejecting uncorrelated noise (Fahad &amp; Bulut).</li>
  <li><strong>Polynomial Regression (NDR):</strong> Sobehy et al. model the CSI amplitude curve across subcarriers using piece-wise polynomial coefficients, reducing the feature dimension by 14&times; with zero degradation in positioning accuracy.</li>
  <li><strong>Radio Image Generation (STFT):</strong> Gao et al. convert time-series subcarrier streams into 2D Doppler spectrograms (<i>W</i> &times; <i>H</i> images), allowing 2D Convolutional Neural Networks to treat CSI like computer vision imagery.</li>
</ul>

<!-- SECTION 4 -->
<h2>4. Comparative Taxonomy of Machine Learning &amp; Deep Learning Architectures</h2>
<p>
The table below systematically evaluates all algorithmic paradigms encountered across the 16 survey papers, assessing their mathematical characteristics, training complexity, and suitability for real-time edge microcontrollers (ESP32):
</p>

<table>
  <thead>
    <tr>
      <th style="width: 17%;">Architecture</th>
      <th style="width: 26%;">Mathematical Formulation</th>
      <th style="width: 27%;">Strengths &amp; Capabilities</th>
      <th style="width: 15%;">Limitations</th>
      <th style="width: 15%;">Edge / ESP32 Feasibility</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Decision Trees (CART)</strong><br><em>(Baseline Workspace)</em></td>
      <td>Recursive binary splits minimizing Gini Impurity: <i>I<sub>G</sub></i> = 1 &minus; &sum; <i>p<sub>i</sub></i><sup>2</sup></td>
      <td>Deterministic <i>O</i>(depth) inference; no transcendental operations; static C-array execution</td>
      <td>Cannot learn raw spectral patterns without explicit feature engineering</td>
      <td><span class="badge badge-edge">Optimal (Microseconds, &lt;10 KB RAM)</span></td>
    </tr>
    <tr>
      <td><strong>Extreme Learning Machine (ELM)</strong></td>
      <td>Single-layer random projection + Ridge regression: &beta; = <i>Y</i><sup><i>T</i></sup> (&Sigma; &Sigma;<sup><i>T</i></sup> + &gamma;<i>I</i>)<sup>&minus;1</sup> &Sigma;<sup><i>T</i></sup></td>
      <td>Closed-form analytical training (no gradient descent / backpropagation); universal approximator</td>
      <td>Requires large hidden neuron count (<i>n</i> = 10<sup>4</sup>) for complex non-linear boundaries</td>
      <td><span class="badge badge-edge">High for inference (&beta;<sup><i>T</i></sup> &phi;(<i>Wx</i>))</span></td>
    </tr>
    <tr>
      <td><strong>Physics-Guided XGBoost (PMLF)</strong></td>
      <td>Newton cooling residual regularization added to gradient boosted decision trees</td>
      <td>Incorporates physical laws into loss function; avoids overfitting in dynamic thermal/RF drift</td>
      <td>Requires custom training loop; ensemble of hundreds of trees increases flash storage</td>
      <td><span class="badge badge-sensing">Moderate (Feasible via tree pruning)</span></td>
    </tr>
    <tr>
      <td><strong>Deep Belief Networks (DBN / RBM)</strong></td>
      <td>Stacked Restricted Boltzmann Machines trained via Contrastive Divergence (CD-1)</td>
      <td>Generative pretraining captures multi-antenna CSI amplitude probability distributions</td>
      <td>High training time; largely superseded by modern convolutional and residual networks</td>
      <td><span class="badge badge-telecom">Low (Too slow for bare-metal MCU)</span></td>
    </tr>
    <tr>
      <td><strong>Convolutional Neural Networks (CNN)</strong></td>
      <td>Spatial/temporal convolution with shared kernels: <i>y</i> = &sigma;(<i>W</i> * <i>x</i> + <i>b</i>)</td>
      <td>Local receptive fields extract translation-invariant Doppler spectrograms and multi-antenna patterns</td>
      <td>High floating-point multiplication count; requires hardware buffer management</td>
      <td><span class="badge badge-sensing">Moderate (Requires INT8 quantization)</span></td>
    </tr>
    <tr>
      <td><strong>Multi-Resolution CNN (CRNet)</strong></td>
      <td>Parallel convolutional branches with multiple kernel sizes (3&times;3, 1&times;9, 9&times;1)</td>
      <td>Simultaneously captures fine-grained subcarrier details and wideband background trends</td>
      <td>Increased parameter count and memory access bandwidth during inference</td>
      <td><span class="badge badge-telecom">Server-Side Preferred</span></td>
    </tr>
    <tr>
      <td><strong>Recurrent Networks (LSTM / BiLSTM)</strong></td>
      <td>Gated memory cells (input <i>i<sub>t</sub></i>, forget <i>f<sub>t</sub></i>, output <i>o<sub>t</sub></i>, state <i>C<sub>t</sub></i>)</td>
      <td>Captures long-term sequential temporal dependencies across continuous human activity transitions</td>
      <td>Sequential bottleneck prevents GPU parallelization; high SRAM state overhead</td>
      <td><span class="badge badge-telecom">Unfeasible on ESP32 SRAM</span></td>
    </tr>
    <tr>
      <td><strong>Transformers &amp; Attention</strong></td>
      <td>Scaled dot-product self-attention: Softmax((<i>Q K<sup>T</sup></i>) / &radic;<i>d<sub>k</sub></i>) <i>V</i></td>
      <td>Global receptive field; dynamic token weighting; state-of-the-art HAR benchmark accuracy</td>
      <td>Quadratic computational complexity <i>O</i>(<i>L</i><sup>2</sup>); prohibitive memory footprint</td>
      <td><span class="badge badge-telecom">Server / GPU Only</span></td>
    </tr>
    <tr>
      <td><strong>Deep Autoencoders (CsiNet / EFNet)</strong></td>
      <td>Bottleneck encoder-decoder: <i>s</i> = <i>f</i><sub>enc</sub>(<i>H</i>), <i>H&#770;</i> = <i>f</i><sub>dec</sub>(<i>s</i>)</td>
      <td>Compresses high-dimensional CSI (16&times; to 64&times;) into compact codewords with residual refinement</td>
      <td>Requires symmetric training dataset; reconstruction artifacts at very low CR</td>
      <td><span class="badge badge-edge">Encoder on Edge, Decoder on Server</span></td>
    </tr>
  </tbody>
</table>

<!-- SECTION 5 -->
<h2>5. Detailed Review of the 16 Research Papers</h2>

<div class="paper-card">
  <div class="paper-title">1. Machine Learning Techniques for Wi-Fi CSI-Based Recognition and Sensing: A Comprehensive Review</div>
  <div class="paper-meta">P. Sai, K. G. et al. &bull; <em>IEEE Internet of Things Journal</em>, Vol. 13, 2026</div>
  <p><strong>Core Contribution:</strong> Comprehensive survey mapping over a decade of Wi-Fi CSI sensing literature into hardware platforms, signal sanitization methods, deep learning architectures, and public benchmark datasets (Widar 3.0, WiAR, SignFi, FallDeFi). Evaluates cross-environment generalization, domain adaptation, and few-shot learning for ambient sensing.</p>
  <p><strong>Key Takeaways for Thesis:</strong> Provides the definitive literature taxonomy and established baseline comparison standards for human activity classification and vital sign monitoring.</p>
</div>

<div class="paper-card">
  <div class="paper-title">2. CSI-Based Device-Free Wireless Localization and Activity Recognition Using Radio Image Features</div>
  <div class="paper-meta">Q. Gao, J. Wang, X. Ma et al. &bull; <em>IEEE Transactions on Vehicular Technology</em>, Vol. 66, No. 11, Nov. 2017</div>
  <p><strong>Core Contribution:</strong> Converts 90 raw CSI streams (Intel 5300, 3 antennas &times; 30 subcarriers) into 2D time-frequency radio images using Butterworth high-pass filtering and Short-Time Fourier Transform (STFT). Employs Support Vector Machines (SVM) and Extreme Learning Machines (ELM) for joint localization and HAR.</p>
  <p><strong>Results:</strong> Achieved <strong>&gt;96% recognition accuracy</strong> across 6 distinct human activities and sub-meter (&lt;0.82 m) indoor localization error in dynamic multipath environments.</p>
</div>

<div class="paper-card">
  <div class="paper-title">3. WiFi CSI based Liquid Temperature Prediction: A Physics-Guided Machine Learning Approach</div>
  <div class="paper-meta">N. Fahad &amp; E. Bulut &bull; <em>IEEE WoWMoM</em>, June 2025</div>
  <p><strong>Core Contribution:</strong> Directly employs the <strong>ESP32-CSI-Toolkit</strong> on NodeMCU-32S (ESP32-WROOM-32) operating at 2.4 GHz with 52 active subcarriers. Proposes the Physics-Guided Machine Learning Framework (PMLF), fusing PCA dimensionality reduction with Newton's Law of Cooling as a differential equation regularizer for XGBoost.</p>
  <p><strong>Results:</strong> Achieved a Mean Absolute Error of <strong>0.86 &deg;C</strong> in liquid temperature prediction, proving that low-cost ESP32 CSI can perform high-precision physical-layer parameter estimation.</p>
</div>

<div class="paper-card">
  <div class="paper-title">4. CSI-based Fingerprinting for Indoor Localization (DeepFi)</div>
  <div class="paper-meta">X. Wang, L. Gao, S. Mao, and S. Pandey &bull; <em>IEEE Transactions on Vehicular Technology</em>, Vol. 66, No. 1, Jan. 2017</div>
  <p><strong>Core Contribution:</strong> First work to apply deep learning to CSI amplitude fingerprinting. Uses a 4-layer Deep Belief Network (stacked Restricted Boltzmann Machines trained greedily via CD-1) to capture the statistical distribution of 90 CSI subcarrier amplitudes across 3 antennas, paired with an online Radial Basis Function (RBF) probabilistic positioning algorithm.</p>
  <p><strong>Results:</strong> Median localization error of <strong>0.89 m</strong> in living room and <strong>1.45 m</strong> in a multi-room laboratory, drastically outperforming FIFIR, Horus, and maximum likelihood baselines.</p>
</div>

<div class="paper-card">
  <div class="paper-title">5. Free Your CSI &mdash; A Channel State Information Extraction System for Modern Wi-Fi Chipsets</div>
  <div class="paper-meta">F. Gringoli, M. Schulz, J. Link, M. Hollick &bull; <em>ACM WiNTECH</em>, Oct. 2019</div>
  <p><strong>Core Contribution:</strong> Developed the open-source <strong>Nexmon CSI Extractor</strong> by reverse-engineering and patching Broadcom/Cypress COTS Wi-Fi firmware (BCM4339, BCM43455, BCM4366). Enables high-resolution CSI capture on consumer devices (Raspberry Pi 3B+/4B, Nexus smartphones, Asus RT-AC86U router) over 20/40/80 MHz channels with up to 256 subcarriers and 4&times;4 MIMO.</p>
</div>

<div class="paper-card">
  <div class="paper-title">6. NDR: Noise and Dimensionality Reduction of CSI for Indoor Positioning Using Deep Learning</div>
  <div class="paper-meta">A. Sobehy, E. Renault, P. Muhlethaler &bull; <em>IEEE Global Conference on Internet of Things</em>, 2019</div>
  <p><strong>Core Contribution:</strong> Introduces a piece-wise polynomial regression technique that fits 3rd-degree polynomials to raw CSI subcarrier amplitude curves, compressing 56 Atheros subcarrier values into 4 polynomial coefficients (<strong>14&times; dimensionality reduction</strong>) while filtering high-frequency noise. A 7-layer MLP achieves <strong>0.58 m</strong> mean positioning error.</p>
</div>

<div class="paper-card">
  <div class="paper-title">7. Extreme Learning Machine and AdaBoost-Based Localization Using CSI and RSSI</div>
  <div class="paper-meta">J. Yan, G. Zhou, W. Ding, and Y. Gao &bull; <em>IEEE Communications Letters</em>, Vol. 25, No. 6, June 2021</div>
  <p><strong>Core Contribution:</strong> Develops a multimodal feature fusion framework combining RSSI with 9 statistical CSI moments (minimum, maximum, mean-to-mean distance, quartile deviation, standard deviation, MAD, kurtosis, skewness, entropy). Classifies locations using an AdaBoost-ELM ensemble.</p>
  <p><strong>Results:</strong> Achieves a mean localization error of <strong>0.84 m</strong>, delivering a 25.6% improvement over standalone single-feature ELM.</p>
</div>

<div class="paper-card">
  <div class="paper-title">8. WiLoc: Massive Measured Dataset of Wi-Fi CSI with Application to Machine-Learning-Based Localization</div>
  <div class="paper-meta">J. Zhang, C. Xu, Y. Shen et al. &bull; <em>IEEE INFOCOM</em>, May 2026</div>
  <p><strong>Core Contribution:</strong> Collects and releases the largest real-world measured CSI dataset: &gt;12,000,000 CSI measurements from over 3,000 APs across 16 buildings and 30 street environments using USRP X310 SDRs and optical ground-truth encoders. Evaluates ResNet and CNN positioning models, reporting a 2.1 m mean error at campus scale.</p>
</div>

<div class="paper-card">
  <div class="paper-title">9. CSI-based Outdoor Localization for Massive MIMO: Experiments with a Learning Approach</div>
  <div class="paper-meta">A. Decurninge, L. G. Ord&oacute;&ntilde;ez, P. Ferrand et al. &bull; <em>IEEE ISWCS</em>, Aug. 2018</div>
  <p><strong>Core Contribution:</strong> Proposes network-side outdoor UE positioning using the normalized spatial sample covariance matrix <i>C</i>(<i>y</i>) = E[<i>h</i>(<i>s</i>,<i>t</i>)<i>h</i>(<i>s</i>,<i>t</i>)<sup>&dagger;</sup>] across <i>N</i> = 56 BS antennas on a Huawei 5G testbed. Uses Extreme Learning Machine (ELM) with 10<sup>4</sup> neurons and ReLU activation, optimized via random matrix deterministic equivalents.</p>
  <p><strong>Results:</strong> Achieved mean error of <strong>9.60 m</strong> (median <strong>7.56 m</strong>), demonstrating that sample covariance captures spatial scattering while eliminating time-varying oscillator phase noise.</p>
</div>

<div class="paper-card">
  <div class="paper-title">10. Deep Learning-based CSI Feedback in Wi-Fi Systems (EFNet)</div>
  <div class="paper-meta">F. Qi, J. Guo, Y. Cui, X. Li, C.-K. Wen, S. Jin &bull; <em>IEEE ISCEIC</em>, Aug. 2024</div>
  <p><strong>Core Contribution:</strong> Designs EFNet, an autoencoder framework for IEEE 802.11ac/ax Wi-Fi CSI explicit feedback. Compresses singular value decomposition (SVD) beamforming matrices <i>V</i> directly using an encoder at the STA and reconstructs them at the AP using <strong>Channel Attention Refine Blocks (CARBs)</strong> with LeakyReLU and element-wise channel gating.</p>
  <p><strong>Results:</strong> Tested on Intel 5300 (3&times;2) and Openwifi SDR (2&times;1, 52 subcarriers). Cut feedback overhead by <strong>80.77%–87.24%</strong> and boosted net throughput by up to <strong>+30.72%</strong>.</p>
</div>

<div class="paper-card">
  <div class="paper-title">11. Deep Learning for Massive MIMO CSI Feedback (CsiNet)</div>
  <div class="paper-meta">C.-K. Wen, W.-T. Shih, and S. Jin &bull; <em>IEEE Wireless Communications Letters</em>, Vol. 7, No. 5, Oct. 2018</div>
  <p><strong>Core Contribution:</strong> The seminal landmark paper introducing deep learning autoencoders to Massive MIMO CSI feedback. Applies 2D-DFT to transform spatial-frequency CSI into the angular-delay domain, truncating zero-delay rows. Uses convolutional layers + fully connected projection at the encoder, and RefineNet units with residual identity connections at the decoder.</p>
  <p><strong>Results:</strong> Reconstructs CSI in <strong>0.0035 s</strong> (52&times;–163&times; faster than LASSO, TVAL3, and BM3D-AMP) while retaining superior beamforming cosine similarity even at 1/16 to 1/64 compression ratios.</p>
</div>

<div class="paper-card">
  <div class="paper-title">12. Overview of Deep Learning-Based CSI Feedback in Massive MIMO Systems</div>
  <div class="paper-meta">J. Guo, C.-K. Wen, S. Jin, and G. Y. Li &bull; <em>IEEE Transactions on Communications</em>, Vol. 70, No. 12, Dec. 2022</div>
  <p><strong>Core Contribution:</strong> Definitive comprehensive survey synthesizing 180+ DL-based CSI feedback works into seven core categories: receptive field expansion (CsiNet+), multi-resolution (CRNet), fully convolutional (ConvCsiNet), attention models (TransNet, CsiFormer), generative frameworks (DCGAN, PRVNet), and multi-domain correlation utilization (time, frequency, bidirectional reciprocity).</p>
  <p><strong>Practical Insights:</strong> Details &mu;-law non-uniform quantization, weight pruning (pruning 97.2% of FC weights with &lt;0.24 dB accuracy loss), and 1-bit binarized neural networks (BCsiNet).</p>
</div>

<div class="paper-card">
  <div class="paper-title">13. End-to-End Deep Learning for CSI Estimation and Feedback in Large-Scale RIS-Assisted Wireless Systems</div>
  <div class="paper-meta">S. S. Alam, Y. Zhao, H. Tang, W. Wang, E. Topsakal, and M. Song &bull; <em>IEEE TMLCN</em>, Sept. 2026</div>
  <p><strong>Core Contribution:</strong> Proposes <strong>E2E-CsiNet</strong> for Reconfigurable Intelligent Surfaces (RIS) with 1,296 reflecting elements. Uses DSRNet (super-resolution and spatial attention) to reconstruct full CSI from only 16 active elements (1.2% pilot coverage), coupled with DCFNet (squeeze-and-excitation channel attention encoder + parallel dilated convolution channel-denoiser decoder).</p>
  <p><strong>Results:</strong> Trained with compound loss <i>L</i><sub>total</sub> = <i>L</i><sub>MSE</sub> + 0.1 <i>L</i><sub>phase</sub> + 0.1 <i>L</i><sub>amp</sub>. Proved that squared phase difference loss improves NMSE by 25% over pure MSE.</p>
</div>

<div class="paper-card">
  <div class="paper-title">14. Machine Learning Codebook Design for Initial Access and CSI Type-II Feedback in Sub-6-GHz 5G NR</div>
  <div class="paper-meta">R. M. Dreifuerst and R. W. Heath Jr. &bull; <em>IEEE Transactions on Wireless Communications</em>, Vol. 23, No. 6, June 2024</div>
  <p><strong>Core Contribution:</strong> Unifies 5G NR beam sweeping, SSB initial access, CSI-RS beam refinement, and Type-II feedback into a machine learning framework. Proposes <strong>Beamspace-Codex (BSC)</strong>, a CNN mapping SSB beamspace observations to optimal Right Singular Vector (RSV) codebooks using cosine distance loss <i>d</i><sub>cos</sub>(<i>a</i>, <i>b</i>) = 1 &minus; (<i>a</i><sup>*</sup><i>b</i>) / (||<i>a</i>|| ||<i>b</i>||).</p>
  <p><strong>Results:</strong> Tested on QuaDRiGa 3D channel simulations (3.5 GHz, 32 antennas, 200 users). Achieved <strong>2–3 dB RSRP gain</strong> over DFT codebooks; fine-tuning to new site distributions required only 1% of the original compute budget.</p>
</div>

<div class="paper-card">
  <div class="paper-title">15. CSI-4CAST: A Hybrid Deep Learning Model for CSI Prediction</div>
  <div class="paper-meta">B. Cheng et al. &bull; <em>IEEE Transactions on Machine Learning in Communications and Networking</em>, Vol. 4, 2026</div>
  <p><strong>Core Contribution:</strong> Addresses channel aging in high-mobility Massive MIMO systems. Employs 2D-IDFT to transform spatial-frequency CSI into the delay domain, followed by a CNN residual block, lightweight ShuffleNet feature extraction, a Transformer temporal sequence module, and Adaptive Correction Layers (ACL) to forecast future CSI states up to 10 ms ahead.</p>
</div>

<div class="paper-card">
  <div class="paper-title">16. CSI: A Hybrid Deep Model for Fake News Detection</div>
  <div class="paper-meta">N. Ruchansky, S. Seo, and Y. Liu &bull; <em>ACM CIKM</em>, Nov. 2017</div>
  <p><strong>Scope Clarification:</strong> Examined and classified as out of wireless sensing scope. The acronym "CSI" in this paper denotes a natural language processing architecture ("Capture, Score, and Integrate") analyzing tweet text, temporal user engagement, and doc2vec user credibility scores.</p>
</div>

<!-- SECTION 6 -->
<h2>6. Edge Intelligence: Linking Theory to the Local ESP32 HAR Implementation</h2>
<p>
The user's thesis repository contains a working on-device machine learning prototype in <code>human+activity+recognition+using+smartphones/ESP32_Tree_Test/</code>:
</p>

<ul>
  <li><code>train_baseline.py</code>: Trains a <code>DecisionTreeClassifier(max_depth=8/15)</code> on 561 inertial features from the UCI HAR dataset.</li>
  <li><code>export_tree.py</code>: Transpiles the scikit-learn decision tree into static C++ arrays (<code>feature_indices[]</code>, <code>thresholds[]</code>, <code>left_children[]</code>, <code>right_children[]</code>, <code>classes[]</code>) stored in <code>tree_model.h</code>.</li>
  <li><code>ESP32_Tree_Test.ino</code>: Executes real-time classification directly on bare-metal ESP32 hardware using zero-overhead pointer traversals:</li>
</ul>

<div class="formula-box" style="text-align: left; font-family: Consolas, monospace; font-size: 8.5pt;">
int predictActivity(const float* features) {<br>
&nbsp;&nbsp;&nbsp;&nbsp;int node = 0;<br>
&nbsp;&nbsp;&nbsp;&nbsp;while (feature_indices[node] != -1) {<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if (features[feature_indices[node]] &lt;= thresholds[node]) {<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;node = left_children[node];<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} else {<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;node = right_children[node];<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br>
&nbsp;&nbsp;&nbsp;&nbsp;}<br>
&nbsp;&nbsp;&nbsp;&nbsp;return classes[node];<br>
}
</div>

<h3>6.1 Bridging Smartphone Sensor HAR to Device-Free Wi-Fi CSI HAR</h3>
<p>
While the existing prototype uses 561 wearable sensor features, the survey literature (Yan et al., Fahad &amp; Bulut, Gao et al.) demonstrates how to build an equivalent, ultra-compact <strong>Wi-Fi CSI feature pipeline</strong> that feeds directly into the exact same ESP32 C++ decision tree engine:
</p>

<ol>
  <li><strong>Subcarrier Acquisition:</strong> ESP32 captures 52 active OFDM subcarriers in 20 MHz HT20 mode via <code>esp_wifi_set_csi_rx_cb()</code>.</li>
  <li><strong>Denoising &amp; PCA:</strong> A 5-point moving median filter suppresses outliers. The 52 subcarriers are projected onto the top <strong>3 Principal Components (PCs)</strong>, capturing &gt;85% of movement variance.</li>
  <li><strong>Statistical Moment Extraction:</strong> For each of the 3 principal component streams over a 1-second sliding window (100 packets at 100 Hz), compute the 9 statistical features defined by Yan et al.:
    <ul>
      <li><i>f</i><sub>1</sub>: Minimum amplitude</li>
      <li><i>f</i><sub>2</sub>: Maximum amplitude</li>
      <li><i>f</i><sub>3</sub>: Mean amplitude</li>
      <li><i>f</i><sub>4</sub>: Mean-to-Mean Distance (MMD)</li>
      <li><i>f</i><sub>5</sub>: Quartile Deviation</li>
      <li><i>f</i><sub>6</sub>: Standard Deviation</li>
      <li><i>f</i><sub>7</sub>: Median Absolute Deviation (MAD)</li>
      <li><i>f</i><sub>8</sub>: Kurtosis (peakedness of Doppler shift)</li>
      <li><i>f</i><sub>9</sub>: Skewness (asymmetry of motion energy)</li>
    </ul>
  </li>
  <li><strong>Compact Vector:</strong> 3 PCs &times; 9 metrics = <strong>27 features</strong>. This is a <strong>20.8&times; reduction</strong> compared to the 561 inertial features, dramatically accelerating on-chip feature extraction while enabling true <em>device-free, contactless activity recognition</em> on a $4 microcontroller.</li>
</ol>

<!-- SECTION 7 -->
<h2>7. Recommended Thesis Chapter Blueprint</h2>
<p>
To present a cohesive, highly rigorous thesis dissertation for the Department of Computer Science and Engineering, the following 6-chapter structure is recommended:
</p>

<ul>
  <li><strong>Chapter 1: Introduction &amp; Research Motivation</strong>
    <br>Ambient intelligence, limitations of wearable sensors (compliance, battery), emergence of device-free Wi-Fi CSI sensing, motivation for edge intelligence on low-cost microcontrollers (ESP32).
  </li>
  <li><strong>Chapter 2: Literature Review &amp; Theoretical Background</strong>
    <br>Evolution of CSI extraction tooling (Intel 5300 &rarr; Atheros &rarr; Nexmon &rarr; ESP32-CSI-Toolkit); deep learning for CSI (CsiNet, EFNet, E2E-CsiNet); indoor positioning and HAR taxonomy.
  </li>
  <li><strong>Chapter 3: Physical-Layer Channel Modeling &amp; Signal Sanitization</strong>
    <br>OFDM channel response; Doppler frequency shift formulation; hardware phase distortion (SFO, CFO, PBD); linear regression phase unwrapping; Butterworth and Hampel filtering; PCA dimensionality reduction.
  </li>
  <li><strong>Chapter 4: Methodology: Contactless CSI-HAR &amp; Embedded TinyML Engine</strong>
    <br>Comparative study: Wearable sensor HAR (UCI HAR baseline) vs. Contactless CSI HAR; the 27-dimensional PCA statistical moment pipeline; decision tree optimization, depth pruning, and automated C++ transpilation.
  </li>
  <li><strong>Chapter 5: Experimental Evaluation &amp; Benchmarking</strong>
    <br>Hardware testbed configuration (ESP32 TX/RX nodes, 2.4 GHz, 52 subcarriers); benchmark results on 6 activities (walking, sitting, standing, jumping, empty room); inference latency (&mu;s), heap memory utilization, and agreement between Python and ESP32.
  </li>
  <li><strong>Chapter 6: Conclusion, Limitations &amp; Future Directions</strong>
    <br>Summary of contributions; multi-person interference challenges; future integration of Transformer/attention accelerators on TinyML edge silicon.
  </li>
</ul>

</body>
</html>
"""

html_path = os.path.abspath("survey_report.html")
pdf_path = os.path.abspath("Wi-Fi_CSI_Sensing_and_HAR_Comprehensive_Survey.pdf")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
cmd = [
    chrome_path,
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    f"--print-to-pdf={pdf_path}",
    html_path
]

print("Rendering improved HTML to PDF with Chrome...")
res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
print("Chrome exit code:", res.returncode)

if os.path.exists(pdf_path):
    size_kb = os.path.getsize(pdf_path) / 1024
    print(f"SUCCESS: Generated PDF at {pdf_path} ({size_kb:.2f} KB)")
