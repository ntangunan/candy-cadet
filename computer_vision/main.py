"""Candy Cadet basic real-time object detection prototype."""

import argparse
import cv2

from .camera import Camera
from .config import (
    CAMERA_HEIGHT,
    CAMERA_WIDTH,
    CONFIDENCE_THRESHOLD,
    DISPLAY_WINDOW,
    IMAGE_SIZE,
    MODEL_PATH,
)
from .detector import ObjectDetector
from .visualizer import draw_detections


def run(args):
    camera = None

    try:
        camera = Camera(
            source=args.camera,
            width=args.width,
            height=args.height,
            use_picamera=args.picamera,
        )
        detector = ObjectDetector(
            model_path=args.model,
            confidence=args.confidence,
            image_size=args.image_size,
        )

        print("Candy Cadet CV running. Press q or ESC in the video window to quit.")

        while True:
            ok, frame = camera.read()
            if not ok or frame is None:
                print("Camera frame could not be read; stopping.")
                break

            detections = detector.detect(frame)
            display_frame = draw_detections(frame, detections)

            # Initial structured output for later integration with the robot.
            for detection in detections:
                print(
                    f"{detection.label}: confidence={detection.confidence:.2f}, "
                    f"center_px={detection.center}, bbox={detection.bbox}"
                )

            cv2.imshow(DISPLAY_WINDOW, display_frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break

    finally:
        if camera is not None:
            camera.release()
        cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--camera", type=int, default=0, help="USB webcam index")
    parser.add_argument("--picamera", action="store_true", help="use Raspberry Pi Camera Module via Picamera2")
    parser.add_argument("--model", default=MODEL_PATH, help="YOLO model/weights path")
    parser.add_argument("--confidence", type=float, default=CONFIDENCE_THRESHOLD)
    parser.add_argument("--image-size", type=int, default=IMAGE_SIZE)
    parser.add_argument("--width", type=int, default=CAMERA_WIDTH)
    parser.add_argument("--height", type=int, default=CAMERA_HEIGHT)
    args = parser.parse_args()

    if not 0.0 <= args.confidence <= 1.0:
        parser.error("--confidence must be between 0 and 1")

    run(args)


if __name__ == "__main__":
    main()
