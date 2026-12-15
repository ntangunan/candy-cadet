"""YOLO object detector wrapper.

This is deliberately separate from camera capture so the detector can later
be replaced with a Raspberry Pi AI HAT / Hailo inference backend.
"""

from ultralytics import YOLO
from .detection import Detection


class ObjectDetector:
    def __init__(self, model_path="yolo11n.pt", confidence=0.45, image_size=640):
        self.model = YOLO(model_path)
        self.confidence = confidence
        self.image_size = image_size

    def detect(self, frame) -> list[Detection]:
        """Run inference on one BGR frame and return normalized detections."""
        results = self.model.predict(
            source=frame,
            conf=self.confidence,
            imgsz=self.image_size,
            verbose=False,
        )

        detections = []
        if not results:
            return detections

        result = results[0]
        if result.boxes is None:
            return detections

        names = result.names
        for box in result.boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            left, top, right, bottom = (
                int(value) for value in box.xyxy[0].tolist()
            )

            detections.append(
                Detection(
                    class_id=class_id,
                    label=names[class_id],
                    confidence=confidence,
                    bbox=(left, top, right, bottom),
                )
            )

        return detections
