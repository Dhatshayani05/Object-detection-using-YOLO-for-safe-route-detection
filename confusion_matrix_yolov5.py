import os
from ultralytics import YOLO
import cv2
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np

#Load YOLOv8
model = YOLO("yolov5s.pt")

#Manually labeled ground truths for demo
GROUND_TRUTH = {
    'accident1.jpg': ['person', 'car'],
    'accident2.jpeg': ['car', 'truck'],
    'accident3.jpg': ['person', 'bus'],
    'traffic1.avif': ['car', 'bus'],
    'crowd1.jpeg': ['person']
}

ALL_CLASSES = sorted(list(set(cls for labels in GROUND_TRUTH.values() for cls in labels)))
print(f" Evaluating classes: {ALL_CLASSES}")

# One-hot encode helper
def one_hot_encode(labels, all_classes):
    return [1 if cls in labels else 0 for cls in all_classes]

# Process images
y_true = []
y_pred = []

print(y_pred)
folder_path = "input_images/india_gate"

for filename in GROUND_TRUTH:
    img_path = os.path.join(folder_path, filename)
    if not os.path.exists(img_path):
        print(f" Skipping {filename} (not found)")
        continue

    print(f"Analyzing: {filename}")
    image = cv2.imread(img_path)
    results = model(image)
    
    detected = set()
    for result in results:
        for box in result.boxes:
            cls = int(box.cls[0])
            name = result.names[cls]
            detected.add(name)

    true_vec = one_hot_encode(GROUND_TRUTH[filename], ALL_CLASSES)
    pred_vec = one_hot_encode(detected, ALL_CLASSES)

    y_true.append(true_vec)
    y_pred.append(pred_vec)

# Compute metrics
y_true = np.array(y_true)
y_pred = np.array(y_pred)

print("\n Classification Report:")
print(classification_report(y_true, y_pred, target_names=ALL_CLASSES, zero_division=0))

for i, label in enumerate(ALL_CLASSES):
    cm = confusion_matrix(y_true[:, i], y_pred[:, i])
    print(f"\n Confusion Matrix for '{label}':\n{cm}")
