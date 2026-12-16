"""Candy Cadet real-time video stream footage. Port 5000."""

from flask import Flask, Response
from picamera2 import Picamera2
import cv2

app = Flask(__name__)

# Initialize camera
camera = Picamera2()

config = camera.create_video_configuration(
    main={"size": (1280, 720), "format": "RGB888"}
)

camera.configure(config)
camera.start()


def generate_frames():
    while True:
        frame = camera.capture_array()

        # Convert RGB to BGR for OpenCV encoding
        # not needed because Picamera2's RGB888 output is already 
        # arranged in BGR byte order which is what OpenCV expects
        # frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        # success, buffer = cv2.imencode(".jpg", frame)

        success, buffer = cv2.imencode(".jpg", frame)

        if not success:
            continue

        jpg = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" +
            jpg +
            b"\r\n"
        )


@app.route("/")
def index():
    return """
    <html>
        <head>
            <title>Raspberry Pi 5 Camera Feed</title>
        </head>
        <body>
            <h1>Raspberry Pi 5 Live Camera</h1>
            <img src="/video_feed" width="800">
        </body>
    </html>
    """


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=True)