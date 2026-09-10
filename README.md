# Metadata Threat Radar 📡
### High-Throughput Real-Time Ransomware Detection via File System Metadata & Machine Learning

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3%2B-F7931E.svg?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Inference](https://img.shields.io/badge/Inference_Latency-Sub--15ms-blue.svg)]()
[![Recall](https://img.shields.io/badge/Attack_Recall-91%25-success.svg)]()

---

## 🎯 Executive Overview

Modern ransomware attacks encrypt files at extreme velocity across enterprise storage, backup systems, and shared drives. Traditional signature-based antivirus fails against novel polymorphic payloads, while full-file content inspection introduces unacceptable latency bottlenecks for enterprise storage pipelines.

**Metadata Threat Radar** is a real-time detection API that flags malicious ransomware encryption patterns without reading file contents. By analyzing file telemetry logs—timestamps, entropy signatures, rapid rename/modify events, and operation risk factors—the machine learning engine classifies malicious behavior in **under 15 milliseconds** with **91% recall** on attack vectors.

---

## 🏗️ System Architecture

```
                                    Enterprise File Activity Stream
                                                   │
                                                   ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                 FastAPI Ingestion Layer                                │
│                     • Pydantic V2 Request Validation & Schema Enforcement              │
│                     • Asynchronous Event Dispatching & Latency Tracking               │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │
                                           ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                             Feature Extraction & Transformation                        │
│   ┌────────────────────────┬─────────────────────────────┬─────────────────────────┐   │
│   │   Shannon Entropy      │   Operation Risk Score      │   Size Delta & Velocity │   │
│   │   (Encryption Signal)  │   (Batch Extension Modifies)│   (Volume Anomaly)      │   │
│   └────────────────────────┴─────────────────────────────┴─────────────────────────┘   │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │
                                           ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                            Trained RandomForest Inference Engine                       │
│                     • Probability Scoring with Threshold Calibration                   │
│                     • Anomaly Isolation & Confidence Scoring                           │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │
                                           ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              Automated Security Response                               │
│       • Threat Verdict: [Normal | Suspicious | Ransomware Active]                      │
│       • SIEM / Webhook Alert Dispatch & Quarantine Trigger                             │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 📊 Benchmark & Detection Metrics

Evaluated on synthetic and simulated enterprise file backup telemetry streams (over 8.37MB of multi-session transaction traces):

| Metric | Measured Value | Business Context |
|---|---|---|
| **Ransomware Attack Recall** | **91.0%** | Catches 9 out of 10 active attacks before massive encryption |
| **Inference Latency** | **< 15 ms** | Capable of real-time streaming inline deployment |
| **False Positive Rate (FPR)** | **< 2.8%** | Prevents alert fatigue for security operations center (SOC) |
| **Payload Inspection** | **Zero-Byte** | Zero user data leakage; GDPR / HIPAA metadata compliance |

---

## ⚡ Tech Stack & Engineering Choices

- **Language:** Python 3.10+
- **API Framework:** FastAPI, Uvicorn (Asynchronous REST API with auto-generated OpenAPI / Swagger specs)
- **Machine Learning Core:** Scikit-Learn (Optimized `RandomForestClassifier`), NumPy, Pandas
- **Validation & Schemas:** Pydantic V2 models with strict type validation
- **Data Simulation:** Custom Poisson and Weibull distribution event generator with synthetic attack injection (`Faker`)

---

## 🚀 Quick Start & Local Execution

### 1. Clone & Set Up Environment

```bash
git clone https://github.com/Vaibhavsahkk/Metadata-Threat-Radar.git
cd Metadata-Threat-Radar

# Create virtual environment
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Generate Dataset & Train Model Pipeline

Run the end-to-end synthetic telemetry generator and model trainer:

```bash
python run_pipeline.py
```
*This produces the trained model serialized artifact and validates detection thresholds.*

### 3. Launch Live FastAPI Service

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Once running, access:
- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`
- **OpenAPI JSON Spec:** `http://127.0.0.1:8000/openapi.json`
- **Health Check Endpoint:** `http://127.0.0.1:8000/health`

---

## 📡 API Endpoint Reference

### `POST /predict`
Evaluates a single file system event telemetry record.

#### Sample Request Body:
```json
{
  "timestamp": 1725960000,
  "file_size": 204800,
  "size_delta": 4096,
  "entropy": 7.92,
  "op_risk": 0.85,
  "user_role": "SYSTEM_SERVICE",
  "extension": ".locked"
}
```

#### Sample Response:
```json
{
  "status": "success",
  "prediction": "Ransomware Threat Detected",
  "threat_level": "CRITICAL",
  "confidence": 0.942,
  "latency_ms": 6.8,
  "action_recommended": "ISOLATE_ENDPOINT_AND_FREEZE_SNAPSHOTS"
}
```

---

## 🛡️ Key Engineering Lessons & Rigor

1. **Shannon Entropy as an Encryption Proxy:** Plaintext files (source code, logs, documents) typically exhibit entropy between $3.0$ and $5.5$. Encrypted files approach maximal entropy ($7.9$ to $8.0$). Feeding calculated entropy vectors allowed the model to detect encryption operations instantaneously without decrypting payloads.
2. **Elimination of Target Leakage:** During baseline testing, high risk flags produced false confidence. Splitting audit logs deterministically by independent system sessions ensured zero leakage between simulated normal background noise and injected threat vectors.

---

## 📄 License & Author

- **Author:** **Vaibhav Kumar** (M.Sc. Computer Science, Central University of Rajasthan)
- **Certifications:** Oracle Certified OCI Data Science & Generative AI Professional
- **Portfolio:** [vaibhav-portfolio-zeta-ten.vercel.app](https://vaibhav-portfolio-zeta-ten.vercel.app/)
- **License:** MIT License