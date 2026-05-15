# Object Detection Using YOLO for Safe Route Detection

## Overview

This application identifies and analyzes safe travel routes using YOLO-based real-time object detection and crime-risk assessment. The system combines computer vision, route safety analysis, and crime probability evaluation to estimate the safest possible route between locations.

The project uses YOLO models to detect potentially risky objects from images or media files and integrates these detections with route-related crime data to generate a hybrid safety score.

The application is built using Flask for the backend and provides interactive visualization and route analysis features.

![Safe Route](./SafeRoute.png)


---

## Features

- **YOLO-Based Object Detection**: Detects risky objects such as vehicles, crowds, and suspicious objects from images or media.
- **Safe Route Analysis**: Evaluates safer travel routes using crime-risk and visual-risk analysis.
- **Hybrid Risk Scoring**: Combines crime probability, YOLO detections, and travel efficiency.
- **Interactive Map Visualization**: Displays route comparisons and safety analysis.
- **Crime Dataset Integration**: Uses historical crime data for route safety estimation.
- **Risk-Based Route Comparison**: Compares alternative routes based on calculated safety scores.
- **Evaluation Metrics**: Includes confusion matrix and model evaluation analysis.

---

## Prerequisites

- Python 3.x

### Required Libraries

- `Flask`
- `OpenCV`
- `NumPy`
- `Pandas`
- `Matplotlib`
- `Ultralytics`
- `YOLO`
- `Folium`

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Dhatshayani05/Object-detection-using-YOLO-for-safe-route-detection.git
cd Object-detection-using-YOLO-for-safe-route-detection
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Virtual Environment (Optional)

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

---

## Usage

### Start the Flask Server

```bash
python app.py
```

### Access the Web Interface

Open your browser and navigate to:

```bash
http://localhost:5000/
```

### Route and Risk Analysis

The system evaluates routes using:

- Crime probability data
- YOLO-based visual risk detection
- Travel distance and duration
- Hybrid route safety scoring

The safest route is selected based on the combined risk analysis.

---

## YOLO-Based Detection

The project uses YOLO models including:

- YOLOv5
- YOLOv7
- YOLOv8
- YOLOv11

The system detects objects such as:

- Person
- Car
- Truck
- Crowds
- Suspicious objects
- Accident-prone situations

Each detected object contributes to the overall route risk score.

---

## Files

- **app.py**: Flask application server.
- **route.py**: Handles route analysis and hybrid risk scoring.
- **draw_map.py**: Generates route visualization and map plotting.
- **yolo_risk_from_media.py**: Performs YOLO-based risk detection from images/videos.
- **yolov5_model.py**: YOLO model loading and inference.
- **Updated_Crimes.csv**: Crime dataset used for route safety analysis.
- **templates/**: HTML templates for frontend rendering.

---

## Evaluation and Analysis

The project includes:

- Confusion matrix evaluation
- Route safety comparison
- Accuracy visualization
- Detection result analysis
- Risk score calculation

---

## Research Contribution

This project combines:

- Computer Vision
- Deep Learning
- YOLO-Based Object Detection
- Crime Risk Analysis
- Safe Route Prediction

The integration of visual threat detection with safe route analysis improves route safety estimation and creates a more intelligent public safety system.

---

## Future Enhancements

- Live CCTV feed integration
- Real-time threat monitoring
- CUDA/GPU acceleration
- GPS and navigation integration
- Advanced deep learning threat prediction
- Real-time traffic and crowd analysis

---

## Author

Dhatshayani Natarajan

---

## License

This project is developed for academic and research purposes.