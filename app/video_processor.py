import cv2
import os
from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # small + fast

def process_video(video_path: str):
    cap = cv2.VideoCapture(video_path)
    frame_id = 0
    detections = []

    os.makedirs("output/frames", exist_ok=True)
    os.makedirs("output/annotated", exist_ok=True)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        for r in results:
            for box in r.boxes:
                cls = int(box.cls)
                conf = float(box.conf)
                x1, y1, x2, y2 = box.xyxy[0].tolist()

                # draw rectangle
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0,255,0), 2)
                cv2.putText(frame, f"{model.names[cls]} {conf:.2f}", (int(x1), int(y1)-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 1)

                detections.append({
                    "frame": frame_id,
                    "class": model.names[cls],
                    "confidence": conf,
                    "bbox": [x1, y1, x2, y2]
                })

        # save annotated frame
        cv2.imwrite(f"output/annotated/frame_{frame_id}.jpg", frame)
        frame_id += 1

    cap.release()
    return {
        "frames_processed": frame_id,
        "detections_found": len(detections),
        "detections": detections[:20],
        "annotated_path": "output/annotated/"
    }
