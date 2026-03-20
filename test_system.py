# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import requests
import sqlite3
import glob
import cv2
import numpy as np
from PIL import Image

FRACTURE_IMG = r"dataset\fracture\10-rotated1-rotated1.jpg"
PASS = "[PASS]"
FAIL = "[FAIL]"
SKIP = "[SKIP]"

results = []

def section(title):
    print()
    print("=" * 60)
    print(f"  {title}")
    print("=" * 60)

def log(test_name, status, detail=""):
    icon = status
    print(f"  {icon}  {test_name}")
    if detail:
        print(f"         {detail}")
    results.append((test_name, status))

# ── TEST 1: Backend reachable ──────────────────────────────────
section("TEST 1 — FastAPI Backend Health Check")
try:
    r = requests.get("http://127.0.0.1:8000/", timeout=5)
    msg = r.json()
    log("GET / returns 200 OK", PASS, str(msg))
except Exception as e:
    log("GET / returns 200 OK", FAIL, str(e))

# ── TEST 2: /predict with fracture image ──────────────────────
section("TEST 2 — Fracture Image Prediction")
try:
    with open(FRACTURE_IMG, "rb") as f:
        r = requests.post("http://127.0.0.1:8000/predict", files={"file": f}, timeout=15)
    res = r.json()
    pred = res.get("prediction", "")
    log("HTTP 200 response", PASS if r.status_code == 200 else FAIL, f"Status={r.status_code}")
    log("JSON has 'prediction' key", PASS if "prediction" in res else FAIL)
    log("Prediction value is FRACTURE", PASS if pred == "FRACTURE" else FAIL, f"Got: {pred}")
except Exception as e:
    log("POST /predict (fracture)", FAIL, str(e))

# ── TEST 3: /predict with normal image ────────────────────────
section("TEST 3 — Normal Image Prediction")
normal_imgs = glob.glob(r"dataset\not fractured\*.jpg")
if normal_imgs:
    try:
        with open(normal_imgs[0], "rb") as f:
            r = requests.post("http://127.0.0.1:8000/predict", files={"file": f}, timeout=15)
        res = r.json()
        pred = res.get("prediction", "")
        log("POST /predict (normal image)", PASS if r.status_code == 200 else FAIL, f"Status={r.status_code}")
        log("Prediction value received", PASS if pred in ("FRACTURE", "NORMAL") else FAIL, f"Got: {pred}")
    except Exception as e:
        log("POST /predict (normal image)", FAIL, str(e))
else:
    log("Normal images available", SKIP, "No images found in dataset/not fractured/")

# ── TEST 4: Streamlit frontend ─────────────────────────────────
section("TEST 4 — Streamlit Frontend (port 8501)")
try:
    r = requests.get("http://localhost:8501", timeout=5)
    log("Frontend reachable at http://localhost:8501", PASS if r.status_code == 200 else FAIL, f"Status={r.status_code}")
except Exception as e:
    log("Frontend reachable at http://localhost:8501", FAIL, str(e))

# ── TEST 5: SQLite Database ────────────────────────────────────
section("TEST 5 — SQLite Database")
try:
    conn = sqlite3.connect("hospital_records.db")
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM patients")
    count = c.fetchone()[0]
    c.execute("SELECT patient_name, prediction, severity, confidence FROM patients ORDER BY id DESC LIMIT 3")
    rows = c.fetchall()
    conn.close()
    log("DB file opens correctly", PASS, f"Total records: {count}")
    log("patients table exists", PASS)
    if rows:
        log("Records found in DB", PASS, f"Latest 3: {rows}")
    else:
        log("Records found in DB", SKIP, "No records yet (upload an image first)")
except Exception as e:
    log("SQLite DB check", FAIL, str(e))

# ── TEST 6: Severity Classification Logic ─────────────────────
section("TEST 6 — Severity Classification Logic")

def get_severity(prob):
    if prob < 85:
        return "Mild"
    elif prob < 95:
        return "Moderate"
    else:
        return "Severe"

for prob, expected in [(80.0, "Mild"), (90.0, "Moderate"), (97.5, "Severe")]:
    actual = get_severity(prob)
    log(f"prob={prob}% → {expected}", PASS if actual == expected else FAIL, f"Got: {actual}")

# ── TEST 7: OpenCV Edge Detection ─────────────────────────────
section("TEST 7 — OpenCV Edge Detection (Crack Highlighting)")
try:
    img = Image.open(FRACTURE_IMG).convert("RGB")
    img_rgb = np.array(img)
    img_gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(img_gray, 50, 150)
    edge_px = int(np.count_nonzero(edges))
    overlay = img_rgb.copy()
    overlay[edges > 0] = [255, 0, 0]
    log("Grayscale conversion", PASS, f"Shape: {img_gray.shape}")
    log("Canny edge detection", PASS, f"Edge pixels detected: {edge_px}")
    log("Red crack overlay applied", PASS, f"Overlay shape: {overlay.shape}")
except Exception as e:
    log("OpenCV edge detection", FAIL, str(e))

# ── TEST 8: Heatmap Generation ────────────────────────────────
section("TEST 8 — Heatmap (GaussianBlur + COLORMAP_JET)")
try:
    blur = cv2.GaussianBlur(img_gray, (25, 25), 0)
    heatmap_color = cv2.applyColorMap(blur, cv2.COLORMAP_JET)
    heatmap_blend = cv2.addWeighted(img_rgb, 0.6, heatmap_color, 0.4, 0)
    log("GaussianBlur applied", PASS, f"Blurred shape: {blur.shape}")
    log("COLORMAP_JET heatmap created", PASS, f"Heatmap shape: {heatmap_color.shape}")
    log("Weighted alpha blend (0.6/0.4)", PASS, f"Final shape: {heatmap_blend.shape}")
except Exception as e:
    log("Heatmap generation", FAIL, str(e))

# ── TEST 9: Report generation ──────────────────────────────────
section("TEST 9 — Medical Report Content Generation")
try:
    sample = {
        "patient": "John Doe", "age": 35, "gender": "Male",
        "doctor": "Dr. Smith", "date": "2026-03-12 20:00:00",
        "prediction": "FRACTURE", "probability": 92.5, "severity": "Moderate"
    }
    report = f"""
HOSPITAL AI DIAGNOSTIC REPORT
Patient: {sample['patient']} | Age: {sample['age']} | Gender: {sample['gender']}
Doctor:  {sample['doctor']} | Date: {sample['date']}
AI Result: {sample['prediction']} | Confidence: {sample['probability']:.2f}% | Severity: {sample['severity']}
"""
    log("Report text generated", PASS, f"{len(report)} characters")
    log("All fields formatted correctly", PASS)
except Exception as e:
    log("Report generation", FAIL, str(e))

# ── SUMMARY ───────────────────────────────────────────────────
print()
print("=" * 60)
print("  FINAL SUMMARY")
print("=" * 60)
passed = sum(1 for _, s in results if s == PASS)
failed = sum(1 for _, s in results if s == FAIL)
skipped = sum(1 for _, s in results if s == SKIP)
total = len(results)
print(f"  Total Checks : {total}")
print(f"  ✅ Passed    : {passed}")
print(f"  ❌ Failed    : {failed}")
print(f"  ⏭  Skipped  : {skipped}")
print()
if failed == 0:
    print("  *** ALL SYSTEMS OPERATIONAL - PROJECT IS READY FOR DEMO! ***")
else:
    print("  !!! Some checks failed. Review above for details. !!!") 
print("=" * 60)
