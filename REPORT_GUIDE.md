# Minor Project Report Guide

Fill in your actual name, roll number, department, college, supervisor and academic year. Add screenshots from your own successful run.

## Abstract
This project demonstrates an educational AI-based cyber threat detection workflow. Network-flow feature records are passed to a Random Forest classifier, which predicts normal traffic or one of several simulated threat categories. A FastAPI backend exposes prediction and history endpoints, while a React dashboard displays summary statistics, charts and recent events. The starter model is trained on synthetic data; therefore, its metrics demonstrate the pipeline only and do not establish real-world detection performance.

## Objectives
- Build a basic ML classification pipeline for network-flow records.
- Expose prediction through REST API endpoints.
- Provide single-record and CSV batch analysis.
- Visualize predictions and detection history.
- Evaluate the model with a held-out test set and standard metrics.

## Methodology
1. Generate synthetic labeled flow records.
2. Prepare eight numeric input features.
3. Split data into training and testing subsets.
4. Train a Random Forest classifier.
5. Evaluate using accuracy, weighted precision, recall, F1 and confusion matrix.
6. Serve the model through FastAPI.
7. Display analysis results in React.

## Testing checklist
- [ ] `/api/health` reports model loaded.
- [ ] Single-flow prediction returns class, confidence and severity.
- [ ] Invalid/missing fields are rejected.
- [ ] Valid CSV is accepted.
- [ ] CSV missing required columns is rejected.
- [ ] Dashboard displays prediction history.

## Screenshots to add
Dashboard, single prediction, CSV upload, detection history, Swagger docs, model training output.

## Academic integrity
Do not fabricate college certificates, supervisor signatures, experiments, or research citations. Use actual project-run results and clearly disclose the synthetic dataset.
