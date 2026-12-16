
"""Candy Cadet real-time object detection and annotated video stream. Port 5001."""

import argparse
import cv2

from flask import Flask, Response

from .camera import Camera
from .config import (
    CAMERA_HEIGHT,
    CAMERA_WIDTH,
    CONFIDENCE_THRESHOLD,
    IMAGE_SIZE,
    MODEL_PATH,
)
from .detector import ObjectDetector
from .visualizer import draw_detections


app = Flask(__name__)

camera = None
detector = None


def generate_frames():
    """Read camera frames, run detection, and broadcast annotated video."""

    while True:
        ok, frame = camera.read()

        if not ok or frame is None:
            print("Camera frame could not be read.")
            break

        # Run YOLO detection.
        detections = detector.detect(frame)

        # Draw bounding boxes and labels.
        display_frame = draw_detections(frame, detections)

        # Encode the processed frame as JPEG.
        success, buffer = cv2.imencode(".jpg", display_frame)

        if not success:
            continue

        jpg = buffer.tobytes()

        # Send the frame through the MJPEG stream.
        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + jpg
            + b"\r\n"
        )


@app.route("/")
def index():
    return """
    <html>
        <head>
            <title>Candy Cadet Object Detection</title>
        </head>
        <body>
            <h1>Candy Cadet - Live Object Detection</h1>
            <img src="/video_feed" width="960">
        </body>
    </html>
    """


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


def main():
    global camera, detector

    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument("--model", default=MODEL_PATH)
    parser.add_argument("--confidence", type=float, default=CONFIDENCE_THRESHOLD)
    parser.add_argument("--image-size", type=int, default=IMAGE_SIZE)
    parser.add_argument("--width", type=int, default=CAMERA_WIDTH)
    parser.add_argument("--height", type=int, default=CAMERA_HEIGHT)

    args = parser.parse_args()

    if not 0.0 <= args.confidence <= 1.0:
        parser.error("--confidence must be between 0 and 1")

    try:
        # Initialize the physical Raspberry Pi camera directly.
        camera = Camera(
            width=args.width,
            height=args.height,
            use_picamera=True,
        )

        # Load the YOLO model once.
        detector = ObjectDetector(
            model_path=args.model,
            confidence=args.confidence,
            image_size=args.image_size,
        )

        print("Candy Cadet object detection server running.")
        print("Open http://<YOUR_PI_IP>:5001 on your MacBook.")

        app.run(
            host="0.0.0.0",
            port=5001,
            threaded=True,
        )

    finally:
        if camera is not None:
            camera.release()


if __name__ == "__main__":
    main()
