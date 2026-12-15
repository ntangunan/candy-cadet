"""Draw bounding boxes and useful debug information on camera frames."""

import cv2


def draw_detections(frame, detections):
    for detection in detections:
        left, top, right, bottom = detection.bbox
        center_x, center_y = detection.center

        cv2.rectangle(frame, (left, top), (right, bottom), (0, 220, 80), 2)
        label = f"{detection.label} {detection.confidence:.2f}"
        cv2.putText(
            frame,
            label,
            (left, max(top - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 220, 80),
            2,
            cv2.LINE_AA,
        )
        cv2.circle(frame, (center_x, center_y), 4, (0, 0, 255), -1)

    return frame
