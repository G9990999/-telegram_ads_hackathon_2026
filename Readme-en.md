# Telegram Ads Reach Prediction  
Machine Learning pipeline and REST API for predicting Telegram ad performance (views, clicks, actions) based on CPM, channel metadata, and posting date.

---

## 📌 Project Overview
This project provides:

- Synthetic dataset generators (train + test)
- A preprocessing and training pipeline
- A FastAPI-based prediction service
- Stress tests and property-based tests
- A unified data schema for all datasets

The goal is to simulate realistic Telegram advertising data and build a robust model capable of generalizing across different channel types.

---

## 📁 Project Structure

tg-ads-hack/
│
├── app/
│   ├── main.py                            # FastAPI application
│   ├── schemas.py                      # Pydantic models
│
├── utils/
│   ├── generator.py                  # Synthetic dataset generators
│   ├── util.py                            # Feature engineering helpers
│   ├── validation.py                # Data validation utilities
│   ├── logger.py                        # Logging setup
│
├── scripts/
│   ├── stress_test.py       # Load testing for the API
│
├── tests/                   # Full pytest suite
│
├── models/                  # Saved ML models (joblib)
├── data/                    # Generated datasets
│
├── run.ps1                  # Development launcher
├── pyproject.toml                      # Project configuration
└── README-en.md                          # This file
Код


---

## 📊 Dataset Format

All datasets follow a unified schema:

| Column        | Description |
|---------------|-------------|
| `AD_ID`       | Unique ad identifier |
| `CPM`         | Cost per mille |
| `VIEWS`       | Number of views |
| `CLICKS`      | Number of clicks |
| `ACTIONS`     | Conversions / actions |
| `CHANNEL_NAME`| Telegram channel |
| `DATE`        | Posting date |

Two generators are provided:

### **Training dataset**
Rich, full-featured dataset with clicks and actions.

### **Test dataset**
Simplified dataset normalized to the same schema.

---

## 🚀 Quick Start

### **1. Run everything with one command**

```powershell
.\run.ps1

This will:
    Create a virtual environment
    Install dependencies
    Generate datasets
    Run tests
    Start the API server

🧪 Running Tests
bash

pytest -q

Includes:

    Smoke tests
    Property-based tests (Hypothesis)
    API tests
    Utility tests

🔮 API Usage

Start the server:
bash

uvicorn app.main:app --reload

Send a prediction request:
bash

curl -X POST "http://127.0.0.1:8000/predict" ^
     -H "Content-Type: application/json" ^
     -d "{\"cpm\": 250, \"channel_name\": \"vc_ru\", \"date\": \"2025-01-10\"}"

Response:
json

{
  "views": 1234.56
}

🛠 Development Notes

    The project uses Pydantic v2 and FastAPI lifespan events.
    Synthetic data is deterministic (seeded).
    All datasets are saved under data/.
    The model is loaded from models/model.joblib.

📄 License

MIT License (or specify your own).
🙌 Acknowledgements

This project includes:

    FastAPI
    Pydantic v2
    Hypothesis
    Pandas / NumPy
    Uvicorn

Код


---

If you'd like, I can also prepare:

- a **Makefile** for Linux/macOS  
- a **Dockerfile** for containerized deployment  
- a **train_model.py** template for full ML training  

Just tell me what direction you want to take next.
