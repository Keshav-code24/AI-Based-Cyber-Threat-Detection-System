# AI-Based Cyber Threat Detection System

An educational defensive prototype that classifies **network-flow feature records** into Normal or simulated threat categories using a Random Forest model. React/Vite provides the dashboard and FastAPI serves the model.

> **Important:** This starter uses synthetic data. It is not a production intrusion-detection system, does not capture live packets or block traffic, and does not guarantee real-world detection. Analyze only data you are authorized to use. Do not report synthetic-data metrics as real-world performance.

## Features
- Dashboard statistics and classification chart
- Single-flow ML prediction
- CSV batch analysis (up to 500 records)
- Detection history and severity labels
- FastAPI Swagger documentation
- Optional MongoDB storage; local JSONL fallback

## Stack
React, Vite, Chart.js, Python, FastAPI, scikit-learn, Pandas, NumPy, optional MongoDB.

## Folder structure
```text
backend/
  app/ (main.py, ml.py, schemas.py, storage.py)
  scripts/train_model.py
  data/sample_network_flows.csv
  models/ (generated model and metrics)
  requirements.txt
frontend/
  src/ (App.jsx, main.jsx, style.css)
  package.json
README.md
REPORT_GUIDE.md
```

## Run in VS Code

### Backend — Terminal 1 (macOS)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/train_model.py
uvicorn app.main:app --reload
```
Windows PowerShell: use `py -m venv .venv` and `.venv\Scripts\Activate.ps1`.

API: http://127.0.0.1:8000
Swagger: http://127.0.0.1:8000/docs

### Frontend — Terminal 2
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173.

If backend URL changes, create `frontend/.env` with `VITE_API_URL=http://127.0.0.1:8000`.

## Model inputs
`duration`, `src_bytes`, `dst_bytes`, `packet_count`, `failed_logins`, `syn_count`, `unique_dst_ports`, `connection_rate`.

Classes: `Normal`, `DoS_DDoS`, `Port_Scan`, `Brute_Force`, `Botnet`, `Web_Attack`.

The training script generates reproducible synthetic data, splits it into train/test sets, trains Random Forest, and saves model/metrics in `backend/models/`.

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Backend/model status |
| GET | `/api/overview` | Dashboard totals |
| GET | `/api/metrics` | Training metrics |
| GET | `/api/alerts` | Recent predictions |
| POST | `/api/predict` | Single prediction |
| POST | `/api/predict/batch` | Batch JSON predictions |
| POST | `/api/upload-csv` | CSV upload |

## GitHub push
```bash
git init
git add .
git commit -m "Initial commit: cyber threat detection"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## College report chapters
1. Title page, certificate and declaration (use college-approved formats)
2. Acknowledgement and abstract
3. Introduction and cybersecurity background
4. Problem statement, objectives and scope
5. Literature review with verified research citations
6. Requirement analysis
7. System architecture and data flow
8. Dataset and feature description
9. Methodology and Random Forest
10. Implementation and screenshots
11. Testing and actual results
12. Limitations, future scope and conclusion
13. References

See `REPORT_GUIDE.md` for report-writing prompts and a testing checklist.
