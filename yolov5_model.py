import torch
import cv2
import os

# Load YOLOv5 model
yolov5_model = torch.hub.load('ultralytics/yolov5', 'yolov5s')  # Change 'yolov5s' to 'yolov5m', 'yolov5l', or 'yolov5x' for other models

# Risk weights for detected classes (same as before)
RISK_WEIGHTS = {
    'person': 2,
    'car': 1,
    'bus': 3,
    'truck': 3,
    'motorcycle': 2,
    'bicycle': 1,
    'knife': 5,
    'fire': 5,
    'accident': 5,
}

def get_risk_score_yolov5(results):
    risk_score = 0
    labels = []

    # Iterate through the detected objects in the result
    for *xyxy, conf, cls in results.xywh[0]:  # xywh[0] because it's a batch of size 1
        cls_id = int(cls)
        label = yolov5_model.names[cls_id]  # Get class name
        labels.append(label)
        risk_score += RISK_WEIGHTS.get(label, 0)
    return risk_score, labels

def analyze_image_yolov5(image_path):
    if not os.path.exists(image_path):
        print(f"File not found: {image_path}")
        return

    image = cv2.imread(image_path)
    results = yolov5_model(image)  # Perform detection

    risk, labels = get_risk_score_yolov5(results)
    print(f"[YOLOv5] Risk Score: {risk}")
    print(f"Detected: {labels}")

    # Optional: Draw bounding boxes
    annotated = results.render()[0]
    cv2.imshow("YOLOv5 Detection", annotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


folder_path = "input_images/india_gate"

for filename in os.listdir(folder_path):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        print(f"\n[YOLOv5] Processing: {filename}")
        analyze_image_yolov5(os.path.join(folder_path, filename))
