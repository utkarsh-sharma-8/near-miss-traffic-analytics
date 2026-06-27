# near-miss-traffic-analytics
# 🚦 Near-Miss Traffic Analytics

An AI-powered computer vision system that detects, tracks, and analyzes road users in traffic surveillance videos to identify potential near-miss events before collisions occur.

## 📌 Overview

This project uses YOLO object detection and ByteTrack object tracking to monitor traffic footage, identify interactions between road users, calculate a dynamic risk score, and detect near-miss events in real time.

The system is designed for Smart City traffic surveillance, helping improve road safety through intelligent risk analysis rather than simple object detection.

---

## ✨ Features

- 🚗 Detects multiple road users:
  - Person
  - Bicycle
  - Car
  - Motorcycle
  - Bus
  - Truck

- 🎯 Real-time object detection using YOLO

- 🆔 Multi-object tracking using ByteTrack

- 📍 Track history for each detected object

- 📏 Proximity analysis between road users

- ⚠️ Risk scoring based on:
  - Distance
  - Relative velocity
  - Object type

- 🚨 Near-miss event detection

- 📊 Live dashboard displaying:
  - Near-Miss Count
  - Current Risk Level
  - Vehicles Detected

- 🎥 Annotated output video generation

---

## 🛠️ Tech Stack

- Python
- YOLO (Ultralytics)
- OpenCV
- ByteTrack
- NumPy
- SciPy

---

## 📂 Project Structure

```
near-miss-traffic-analytics/

├── src/
│   ├── app.py
│   ├── config.py
│   └── utils/
│
├── models/
├── data/
│   ├── input/
│   └── output/
│
├── docs/
├── screenshots/
├── videos/
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Pipeline

```
Traffic Video
      │
      ▼
Object Detection (YOLO)
      │
      ▼
Object Tracking (ByteTrack)
      │
      ▼
Track History
      │
      ▼
Proximity Detection
      │
      ▼
Risk Scoring
      │
      ▼
Near-Miss Detection
      │
      ▼
Dashboard & Alerts
      │
      ▼
Annotated Output Video
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/near-miss-traffic-analytics.git
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python src/app.py
```

---

## 🎯 Future Improvements

- Vehicle speed estimation
- Collision prediction
- Traffic heatmaps
- Safety analytics dashboard
- Lane-wise traffic analysis
- Accident detection
- Real-time CCTV integration

---

## 📸 Sample Output

(Add screenshots here)

---

## 📄 License

This project is licensed under the MIT License.
