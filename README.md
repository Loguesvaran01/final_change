# 🦴 QuantumScan — AI Bone Fracture Detection System

A deep-learning powered medical imaging application that detects bone fractures from X-ray images, classifies fracture severity, and generates diagnostic reports. Built with a **FastAPI** backend and a **Streamlit** frontend.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Setup & Installation](#setup--installation)
- [Running the Application](#running-the-application)
- [Dataset Structure](#dataset-structure)
- [Model Architecture](#model-architecture)
- [Usage Guide](#usage-guide)
- [Default Login Credentials](#default-login-credentials)
- [File Descriptions](#file-descriptions)

---

## Overview

**QuantumScan** is an AI-powered bone fracture detection system designed for hospital use. It allows medical professionals to:

- Upload patient X-ray images for instant AI analysis
- Receive fracture/normal predictions with confidence scores
- Classify fracture severity (Mild / Moderate / Severe)
- View visual overlays (edge detection & heatmaps)
- Store patient records in a local SQLite database
- Download diagnostic reports in PDF or DOCX format

---

## Project Structure

```
Bone_Fracture_Project/
│
├── frontend.py               # Main Streamlit UI (QuantumScan dashboard)
├── app.py                    # Alternative Streamlit app (basic version)
├── backend.py                # FastAPI REST API server
│
├── train_model.py            # CNN model training script
├── evaluate_model.py         # Model evaluation with metrics
├── confusion_matrix_graph.py # Confusion matrix visualisation
├── predict.py                # CLI-based single image prediction
├── load_dataset.py           # Dataset loading and validation utility
├── test_system.py            # Full system integration test suite
│
├── fracture_model.h5         # Pre-trained CNN model (Keras/TensorFlow)
├── hospital_records.db       # SQLite patient records database
├── log.txt                   # Application runtime log
│
└── dataset/
    ├── fracture/             # X-ray images labelled as fractured
    └── normal/               # X-ray images labelled as normal
```

---

## Features

- 🔐 **Secure Login** — Role-based login page (admin access)
- 🏠 **Dashboard** — Live stats for total scans, fractures detected, and normal results
- 📤 **X-ray Upload** — Upload `.jpg`, `.jpeg`, or `.png` X-ray images
- 🤖 **AI Prediction** — CNN-based binary classification (FRACTURE / NORMAL)
- 📊 **Confidence Score** — Gauge chart displaying prediction confidence
- 🔴 **Severity Grading** — Classifies fractures as Mild / Moderate / Severe
- 🖼️ **Visual Analysis** — Canny edge detection overlay & thermal heatmap
- 📋 **Patient Records** — Save patient info with SQLite; browse scan history
- 📄 **Report Generation** — Download AI diagnostic reports as PDF or DOCX
- 🌓 **Dark / Light Mode** — Toggle between themes
- 🧪 **System Testing** — Automated integration tests via `test_system.py`

---

## Tech Stack

| Layer        | Technology                          |
|--------------|-------------------------------------|
| Frontend     | Streamlit, Custom CSS, Matplotlib   |
| Backend      | FastAPI, Uvicorn                    |
| AI Model     | TensorFlow / Keras (CNN)            |
| Image Processing | OpenCV, Pillow                  |
| Database     | SQLite3 (built-in)                  |
| Reports      | fpdf2, python-docx                  |
| Data         | NumPy, Pandas, scikit-learn         |
| Visualisation| Matplotlib, Seaborn                 |

---

## Setup & Installation

### Prerequisites

- Python **3.9 – 3.10** (recommended: 3.10)
- `pip` package manager
- Git (optional)

### 1. Clone or Download the Project

```bash
git clone <repository-url>
cd Bone_Fracture_Project
```

Or simply unzip/navigate to the project folder.

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

The application has two components that need to run simultaneously:

### Step 1 — Start the FastAPI Backend

Open a terminal and run:

```bash
uvicorn backend:app --reload --host 127.0.0.1 --port 8000
```

The API will be accessible at: `http://127.0.0.1:8000`  
Interactive API docs: `http://127.0.0.1:8000/docs`

### Step 2 — Start the Streamlit Frontend

Open a **second terminal** and run:

```bash
streamlit run frontend.py
```

The dashboard will open automatically at: `http://localhost:8501`

---

## Dataset Structure

Place your X-ray images into the following folder structure before training:

```
dataset/
├── fracture/       ← Fractured bone X-ray images (.jpg / .png)
└── normal/         ← Normal (non-fractured) X-ray images (.jpg / .png)
```

### Training the Model

If you want to retrain the model from scratch:

```bash
python train_model.py
```

This will save the trained model as `fracture_model.h5`.

### Evaluating the Model

```bash
python evaluate_model.py
```

### Visualising the Confusion Matrix

```bash
python confusion_matrix_graph.py
```

---

## Model Architecture

The CNN model (`fracture_model.h5`) is built with the following architecture:

```
Input: 128×128 grayscale X-ray image
  ↓
Conv2D (32 filters, 3×3, ReLU) → MaxPooling2D (2×2)
  ↓
Conv2D (64 filters, 3×3, ReLU) → MaxPooling2D (2×2)
  ↓
Flatten
  ↓
Dense (128 units, ReLU)
  ↓
Dense (2 units, Softmax)   ← Output: [fracture_prob, normal_prob]
```

- **Optimiser**: Adam
- **Loss**: Categorical Cross-Entropy
- **Input size**: 128 × 128 × 1 (grayscale)
- **Output classes**: 2 (Fracture / Normal)

---

## Usage Guide

1. Open `http://localhost:8501` in your browser.
2. Log in with the default credentials (see below).
3. Fill in the **Patient Information** form (name, age, gender, doctor).
4. Upload an X-ray image (`.jpg`, `.jpeg`, or `.png`).
5. Click **Run AI Analysis** to get the prediction.
6. View the confidence score, severity badge, and visual overlays.
7. Save the patient record and download the diagnostic report if needed.
8. Use the **Patient History** tab to review previous scans.

---

## Default Login Credentials

| Role  | Username | Password |
|-------|----------|----------|
| Admin | `admin`  | `1234`   |

> ⚠️ **Note:** Change these credentials before deploying in a production environment.

---

## File Descriptions

| File                      | Description                                                    |
|---------------------------|----------------------------------------------------------------|
| `frontend.py`             | Full-featured Streamlit dashboard (QuantumScan UI)             |
| `app.py`                  | Lightweight Streamlit app (basic version, no backend required) |
| `backend.py`              | FastAPI server exposing `/predict` endpoint                    |
| `train_model.py`          | Trains a CNN on the dataset and saves `fracture_model.h5`      |
| `evaluate_model.py`       | Evaluates the model and prints classification report           |
| `confusion_matrix_graph.py` | Generates and displays a confusion matrix heatmap            |
| `predict.py`              | CLI tool: predicts fracture from a single image file           |
| `load_dataset.py`         | Utility to load and validate the dataset                       |
| `test_system.py`          | Integration test suite for backend, frontend, and DB           |
| `fracture_model.h5`       | Pre-trained Keras CNN model file                               |
| `hospital_records.db`     | SQLite database storing patient scan records                   |

---

## Running System Tests

With both backend and frontend running, execute:

```bash
python test_system.py
```

This will verify:
- FastAPI backend health
- Fracture/Normal image predictions via API
- Streamlit frontend availability
- SQLite database access
- Severity classification logic
- OpenCV edge detection
- Heatmap generation
- Report content generation

---

## Notes

- The `fracture_model.h5` file (~85 MB) is the pre-trained model. If it is missing, run `train_model.py` first.
- The `hospital_records.db` is auto-created on first launch of `frontend.py`.
- Ensure the `dataset/fracture/` and `dataset/normal/` folders are populated before running `train_model.py`.

---

*Developed as a Final Year Project — QuantumScan AI Medical Imaging System*
