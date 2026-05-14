from ultralytics import YOLO
import cv2
import os

# Load YOLOv8 model
model = YOLO("yolov8n.pt")  # or yolov8s.pt for better accuracy

# Risk weights for detected classes (adjust as needed)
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

def get_risk_score(results):
    risk_score = 0
    labels = []
    for result in results:
        for box in result.boxes:
            cls = int(box.cls[0])
            name = result.names[cls]
            labels.append(name)
            risk_score += RISK_WEIGHTS.get(name, 0)
    return risk_score, labels

def analyze_video_or_image(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    is_video = path.endswith(('.mp4', '.avi', '.mov'))
    if is_video:
        cap = cv2.VideoCapture(path)
        total_risk = 0
        frame_count = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame_count += 1
            results = model(frame)
            risk, labels = get_risk_score(results)
            total_risk += risk

            annotated = results[0].plot()
            cv2.imshow("Detection", annotated)
            if cv2.waitKey(1) == 27:  # ESC key
                break

        cap.release()
        cv2.destroyAllWindows()
        avg_risk = total_risk / frame_count if frame_count else 0
        print(f"Processed {frame_count} frames — Avg Risk Score: {avg_risk:.2f}")

    else:
        image = cv2.imread(path)
        results = model(image)
        risk, labels = get_risk_score(results)
        print(f"Image Risk Score: {risk}")
        print(f"Detected Objects: {labels}")

        annotated = results[0].plot()
        cv2.imshow("Detection", annotated)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

#path to file
if __name__ == "__main__":
    folder_path = "input_images/india_gate"

    for filename in os.listdir(folder_path):
        if filename.endswith(".jpg") or filename.endswith(".png"):
            print(f"\nProcessing: {filename}")
            analyze_video_or_image(os.path.join(folder_path, filename))

def get_risk_score_from_image(image_path):
    if not os.path.exists(image_path):
        print(f"Image not found: {image_path}")
        return 0, []

    image = cv2.imread(image_path)
    results = model(image)
    risk, labels = get_risk_score(results)
    return risk, labels
