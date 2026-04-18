# 🦴 QuantumScan — AI Medical Diagnostics Platform

A premium, deep-learning-powered medical imaging application that detects bone fractures from X-ray images, classifies fracture severity, and generates diagnostic reports in real-time. Built with a high-performance **FastAPI** backend and a state-of-the-art **Streamlit** frontend featuring animated visualizations and a sleek dark mode UI.

---

## 🌟 What's New in v2.0 (Premium UI Update)

QuantumScan has been upgraded with a **professional, modern clinical interface**:
- 🎨 **Sleek Aesthetic Design**: An electric color palette (Cyan & Indigo), dark mode optimized, and glassmorphism elements.
- 🌀 **Animated Scanner Visualizations**: A dynamic, animated AI processing visual on the login screen that mimics an advanced full-body scan.
- 📐 **Refined Dashboard & Login**: Compact, tightly padded input fields and improved responsive typography utilizing Google Fonts (Outfit, Syne, DM Sans).
- ✨ **Enhanced Clinical Badges & Micro-Animations**: High-quality hover effects, glowing cards, and status rings that respond to AI confidence scores.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Running the Application](#running-the-application)
- [Dataset & Model Training](#dataset--model-training)
- [Usage Guide](#usage-guide)
- [Testing & Validation](#testing--validation)

---

## Overview

**QuantumScan** is an AI-powered bone fracture detection system built for hospital and clinical use. It empowers healthcare providers to:
- Upload patient X-ray images for millisecond-speed AI analysis.
- Receive "Fracture" or "Normal" predictions along with robust confidence scores.
- Automatically classify severity (Mild, Moderate, Severe).
- Inspect visual overlays such as Canny edge detection & thermal heatmaps for deeper clinical insights.
- Maintain a local SQLite patient database and generate PDF/DOCX diagnostic reports.

---

## Features

- 🔐 **Secure Login** — Role-based access with a modern, animated authentication portal.
- 🏠 **Dashboard** — Live application statistics: full scan history, total fractures found, and normal results.
- 📤 **Instant Uploads** — Process `.jpg`, `.jpeg`, or `.png` formats instantly.
- 🤖 **AI Prediction** — Custom-trained CNN (Convolutional Neural Network) model for binary classification.
- 📊 **Dynamic Confidence Rings** — Gauge chart visualizations for precise AI confidence feedback.
- 🔴 **Severity Grading** — Instantly assigns and badges fracture severities.
- 🖼️ **Visual Analysis** — Offers overlaid Edge Detection & Heatmap scans side-by-side with original X-rays.
- 📋 **Patient Database** — Saves to `hospital_records.db` using SQLite; easily browse historical scans.
- 📄 **Exportable Reports** — Instantly download detailed AI diagnostics via fpdf2 and python-docx.

---

## Tech Stack

| Layer | Technologies Used |
|---|---|
| **Frontend UI** | Streamlit, Native HTML/CSS, Styled Components, Plotly/Matplotlib |
| **Backend API** | FastAPI, Uvicorn |
| **Deep Learning** | TensorFlow, Keras (CNN), MobileNet (optional) |
| **Computer Vision** | OpenCV, Pillow |
| **Data Storage**| SQLite3 |
| **Report Generation** | fpdf2, python-docx |

---

## Project Structure

```
Bone_Fracture_Project/
├── frontend.py               # Main QuantumScan UI (Streamlit)
├── backend.py                # FastAPI REST API server
├── app.py                    # Lightweight basic Streamlit app version
├── train_model.py            # CNN model training script
├── evaluate_model.py         # Script to test and run evaluations (accuracy, classification reports)
├── confusion_matrix_graph.py # Confusion matrix heatmap visualization
├── test_system.py            # Complete system integration test suite
├── fracture_model.h5         # Pre-trained core CNN model weights
├── hospital_records.db       # Generated SQLite database
└── dataset/                  # Contains `fracture/` and `normal/` directories for training
```

---

## Setup & Installation

### 1. Prerequisites
- **Python 3.9 – 3.10**
- `pip` package manager

### 2. Environment Setup
```bash
git clone <repository-url>
cd Bone_Fracture_Project

python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
# source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Running the Application

QuantumScan consists of two distinct components that operate together. Launch them in separate terminals:

### Step 1: Start the AI Backend (FastAPI)
```bash
uvicorn backend:app --reload --host 127.0.0.1 --port 8000
```
- API Endpoint: `http://127.0.0.1:8000`
- API Docs: `http://127.0.0.1:8000/docs`

### Step 2: Start the Web UI (Streamlit)
```bash
streamlit run frontend.py
```
- Local URL: `http://localhost:8501`

---

## Dataset & Model Training

To retrain the AI, ensure your dataset is organized accurately:
```
dataset/
├── fracture/       # Images of broken bones
└── normal/         # Images of healthy bones
```

**Train the Model:**
```bash
python train_model.py
```

**Evaluate the Model:**
```bash
python evaluate_model.py
python confusion_matrix_graph.py
```

---

## Usage Guide

1. Navigate to `http://localhost:8501`.
2. Login with Default Admin Credentials:
   - **Username**: `admin`
   - **Password**: `admin`
3. Enter patient details, upload the X-ray, and click **Run AI Analysis**.
4. Assess the generated confidence scores, UI badges, and heatmap overlays.
5. Hit **Download PDF Report** to export your findings.

---

## Testing & Validation

Run the built-in system tests to verify backend responses, model predictions, and DB connections:
```bash
python test_system.py
```
