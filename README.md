# 🛡️ Sentinel AI
### AI-Based Cyber Threat Detection System

<p align="center">
  <strong>An Intelligent Network Traffic Classification & Threat Analysis Dashboard</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?logo=react" alt="React"/>
  <img src="https://img.shields.io/badge/ML-Random%20Forest-orange" alt="Machine Learning"/>
  <img src="https://img.shields.io/badge/Project-Academic%20Prototype-success" alt="Project Status"/>
</p>

---

## 📌 About The Project

**Sentinel AI** is an AI-powered cybersecurity application developed to analyse network traffic records and identify potentially suspicious activities using Machine Learning.

The system uses a **Random Forest Classification Algorithm** to classify network traffic into normal and different threat categories. It provides an interactive web dashboard where users can analyse individual network records, upload CSV files for batch analysis, and monitor prediction history.

The application is built using **Python, FastAPI, React.js, and Scikit-learn**.

> **Project Purpose:** This project is developed for educational and academic demonstration. It uses synthetic training data and is not a production-grade intrusion detection or prevention system.

## ✨ Key Features

- 🤖 **Machine Learning Detection:** Classifies network traffic using a Random Forest model.
- 🔍 **Single Prediction:** Analyses individual network traffic records.
- 📂 **CSV Batch Analysis:** Upload and analyse CSV files containing up to 500 records.
- 🚨 **Threat Classification:** Identifies different types of suspicious network activity.
- 📊 **Interactive Dashboard:** Displays traffic statistics and threat distribution.
- 📜 **Detection History:** Maintains a record of recent prediction events.
- ⚡ **REST API:** FastAPI-powered backend for frontend integration.
- 📖 **API Documentation:** Interactive Swagger UI for testing endpoints.
- 💾 **Flexible Storage:** Optional MongoDB integration with local JSONL fallback.

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, Vite |
| Styling | CSS |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn, Random Forest |
| Data Processing | Pandas, NumPy |
| Database / Storage | MongoDB (Optional), JSONL |
| API Documentation | Swagger UI |
| Version Control | Git, GitHub |

## 🏗️ System Architecture

```text
             USER
               |
               v
       REACT WEB DASHBOARD
               |
               v
        FASTAPI BACKEND
               |
               v
       RANDOM FOREST MODEL
               |
               v
       THREAT CLASSIFICATION
               |
        +------+------+
        |             |
        v             v
   PREDICTION      DETECTION
    RESULTS        HISTORY
        |             |
        +------+------+
               |
               v
        DASHBOARD DISPLAY
```

## 🧠 Machine Learning Model

Sentinel AI uses the **Random Forest Classifier**, a supervised machine learning algorithm, to classify network traffic records.

The training script generates reproducible synthetic network-flow data, splits it into training and holdout datasets, trains the model, and calculates evaluation metrics.

### Input Features

The model uses the following eight numerical features:

| Feature | Description |
|---|---|
| `duration` | Connection duration |
| `src_bytes` | Bytes sent from source |
| `dst_bytes` | Bytes sent to destination |
| `packet_count` | Total number of packets |
| `failed_logins` | Number of failed login attempts |
| `syn_count` | SYN packet count |
| `unique_dst_ports` | Unique destination ports |
| `connection_rate` | Network connection rate |

### Supported Threat Categories

| Category | Description |
|---|---|
| Normal | Normal network activity |
| DoS/DDoS | Simulated denial-of-service activity |
| Port Scan | Suspicious port scanning activity |
| Brute Force | Repeated login attempts |
| Botnet | Simulated botnet-related traffic |
| Web Attack | Simulated web attack traffic |

### Model Performance

**Reported Holdout Accuracy: 99.67%**

This result was obtained on the project's generated synthetic dataset. It should not be interpreted as real-world cybersecurity detection accuracy.

## 📊 Dashboard Modules

| Module | Description |
|---|---|
| Overview | Displays traffic and detection statistics |
| Single Prediction | Analyses individual network records |
| CSV Analysis | Performs batch traffic classification |
| Threat Classification | Displays predicted threat categories and severity |
| Detection History | Shows recent prediction events |
| Model Status | Displays backend/model availability |

## 📂 Project Structure

```text
AI-Based-Cyber-Threat-Detection-System/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── ml.py
│   │   ├── schemas.py
│   │   └── storage.py
│   │
│   ├── scripts/
│   │   └── train_model.py
│   │
│   ├── data/
│   │   ├── sample_network_flows.csv
│   │   └── synthetic_training_data.csv
│   │
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── style.css
│   │
│   ├── index.html
│   └── package.json
│
├── README.md
├── REPORT_GUIDE.md
└── .gitignore
```

## ⚙️ Installation & Setup

Follow these steps to run Sentinel AI on your local machine.

### Prerequisites

Make sure the following tools are installed:

- Python 3.10 or above
- Node.js and npm
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Keshav-code24/AI-Based-Cyber-Threat-Detection-System.git

cd AI-Based-Cyber-Threat-Detection-System
```

### Step 2: Setup Backend

```bash
cd backend

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Train the Machine Learning Model

```bash
python scripts/train_model.py
```

This command trains the Random Forest model and generates the model files and evaluation metrics inside `backend/models/`.

### Step 4: Start Backend Server

```bash
uvicorn app.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

### Step 5: Setup Frontend

Open a new terminal window and run:

```bash
cd frontend

npm install

npm run dev
```

Open the frontend in your browser:

`http://localhost:5173`

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Checks backend and model status |
| GET | `/api/overview` | Retrieves dashboard statistics |
| GET | `/api/metrics` | Retrieves model evaluation metrics |
| GET | `/api/alerts` | Retrieves recent detection events |
| POST | `/api/predict` | Predicts an individual traffic record |
| POST | `/api/predict/batch` | Predicts multiple JSON records |
| POST | `/api/upload-csv` | Analyses uploaded CSV files |

## 🧪 Testing & Results

The application was tested through local execution of its backend and frontend components.

Testing included:

- Backend health and model availability checks.
- Dashboard overview and alert retrieval.
- Individual network traffic prediction.
- CSV-based batch analysis.
- Detection history and threat severity display.

The model training script reported **99.67% holdout accuracy on synthetic data**.

## 🔮 Future Enhancements

- Integration with real-world network traffic datasets.
- Real-time network traffic monitoring.
- Improved model evaluation using precision, recall, and F1-score.
- Explainable AI and feature importance visualisation.
- User authentication and role-based access control.
- Advanced alert filtering and report generation.
- Secure deployment with HTTPS and audit logging.

## 👨‍💻 Developer

**Keshav Raj**

GitHub: [@Keshav-code24](https://github.com/Keshav-code24)

Project Repository: [AI-Based-Cyber-Threat-Detection-System](https://github.com/Keshav-code24/AI-Based-Cyber-Threat-Detection-System)

## ⚠️ Disclaimer

Sentinel AI is an educational cybersecurity prototype developed for academic learning and demonstration purposes.

The model is trained on synthetic data and does not capture live network packets, prevent attacks, or guarantee accurate detection in real-world environments.

Use only network data that you are authorised to access.

---

<p align="center">
  <strong>Built with Python, Machine Learning & React</strong>
  <br/>
  <em>Sentinel AI — Learning to Detect. Building to Protect. 🛡️</em>
</p>