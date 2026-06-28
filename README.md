# 🚦 Near-Miss Traffic Analytics System

![Python](https://img.shields.io/badge/Python-3.9-blue)
![YOLO](https://img.shields.io/badge/YOLO-Ultralytics-green)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-red)
![ByteTrack](https://img.shields.io/badge/Tracker-ByteTrack-orange)
![License](https://img.shields.io/badge/License-MIT-blue)

A Computer Vision based traffic analytics system that detects, tracks and analyzes interactions between road users to identify potential **Near-Miss Events** using **YOLO**, **ByteTrack**, and **OpenCV**.

---

# 📌 Project Overview

Road traffic accidents often have warning signs before an actual collision occurs. This project aims to automatically detect these **Near-Miss Events** by analyzing the movement and interaction of different road users such as:

- 🚗 Cars
- 🚌 Buses
- 🚚 Trucks
- 🏍 Motorcycles
- 🚲 Bicycles
- 🚶 Pedestrians

The system performs object detection, multi-object tracking, interaction analysis, risk assessment and visualizes dangerous situations in real-time.

---

# 🎯 Features

- ✅ Object Detection using YOLO
- ✅ Multi-Object Tracking using ByteTrack
- ✅ Persistent Track IDs
- ✅ Road User Filtering
- ✅ Proximity Detection
- ✅ Risk Score Calculation
- ✅ Near-Miss Detection
- ✅ Color-coded Bounding Boxes
- ✅ Risk Visualization
- ✅ Near-Miss Counter
- ✅ Output Video Generation
- ✅ Application Logging

---

# 🏗 System Architecture

```
                Input Video
                     │
                     ▼
          YOLO Object Detection
                     │
                     ▼
          ByteTrack Object Tracking
                     │
                     ▼
          Tracked Object History
                     │
                     ▼
          Proximity Detection
                     │
                     ▼
             Risk Assessment
                     │
                     ▼
          Near-Miss Detection
                     │
                     ▼
      Visualization & Dashboard
                     │
                     ▼
          Annotated Output Video
```

---

# 📂 Project Structure

```
near-miss-traffic-analytics
│
├── data
│   ├── input
│   │      traffic.mp4
│   └── output
│          output.mp4
│
├── logs
│   └── traffic_analytics.log
│
├── src
│   ├── app.py
│   ├── config.py
│   ├── detector.py
│   ├── video.py
│   ├── tracker_utils.py
│   ├── proximity.py
│   ├── risk.py
│   ├── near_miss.py
│   ├── visualization.py
│   └── logger.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙ Technologies Used

- Python
- OpenCV
- Ultralytics YOLO
- ByteTrack
- NumPy

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/near-miss-traffic-analytics.git

cd near-miss-traffic-analytics
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate

### Windows

```bash
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Project

Place your input video inside

```
data/input/
```

Run

```bash
python src/app.py
```

Output video will be generated inside

```
data/output/output.mp4
```

Application logs are stored in

```
logs/traffic_analytics.log
```

---

# 🧠 Risk Assessment

The project computes a **Risk Score** for every interacting pair.

## Risk Formula

```
Risk Score =
Distance Score
+
Object Type Score
+
Motion Score
```

### Distance Score

Measures how close two objects are.

Maximum Score:

```
40
```

---

### Object Type Score

Assigns higher risk to more dangerous interactions.

Examples

| Interaction | Score |
|------------|------|
| Car ↔ Person | 30 |
| Truck ↔ Person | 30 |
| Bus ↔ Person | 30 |
| Car ↔ Bicycle | 25 |
| Car ↔ Motorcycle | 25 |
| Car ↔ Car | 15 |

---

### Motion Score

Measures whether two objects are moving closer together using historical tracking information.

Maximum Score

```
30
```

---

## Final Risk Levels

| Score | Level |
|--------|------|
| 0 – 39 | Low |
| 40 – 69 | Medium |
| 70 – 100 | High |

---

# 🚨 Near-Miss Definition

A Near-Miss event is detected when:

- Risk Score ≥ 70
- High risk persists for multiple consecutive frames
- Objects are actively moving
- Pair is not within the cooldown period

When detected, the system:

- Draws a **Red Bounding Box**
- Displays a **Flashing Near-Miss Alert**
- Updates the Near-Miss Counter
- Logs the event

---

# 🎨 Visualization

The output video uses color-coded annotations.

🟢 Green

Normal tracked object

🟡 Yellow

Objects currently interacting

🔴 Red

Near-Miss Event

Additional overlays include:

- Track IDs
- Risk Score
- Dashboard
- Near-Miss Counter
- Highest Risk Level

---

# 📊 Logging

Application logs are automatically generated.

Example

```
2026-06-28 20:30:12 INFO Processing Started

2026-06-28 20:31:44 WARNING Near-Miss Detected

2026-06-28 20:33:58 INFO Processing Completed
```

---

# 📈 Future Improvements

- DeepSORT Tracker Support
- Vehicle Speed Estimation
- Lane Detection
- Heatmap Generation
- Traffic Density Analysis
- Real-time CCTV Integration
- TensorRT Optimization
- Multi-camera Analytics

---

---

# 👨‍💻 Author

**Utkarsh Sharma**
