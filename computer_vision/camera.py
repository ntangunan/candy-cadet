"""Camera input: Raspberry Pi Camera Module via Picamera2, or USB webcam."""

import cv2


class Camera:
    def __init__(self, source=0, width=640, height=480, use_picamera=False):
        self.use_picamera = use_picamera
        self.camera = None
        self.width = width
        self.height = height

        if use_picamera:
            try:
                from picamera2 import Picamera2
            except ImportError as exc:
                raise RuntimeError(
                    "Picamera2 is not installed. Install it with apt, or run "
                    "without --picamera to use a USB webcam."
                ) from exc

            self.camera = Picamera2()
            config = self.camera.create_video_configuration(
                main={"size": (width, height), "format": "RGB888"}
            )
            self.camera.configure(config)
            self.camera.start()
        else:
            self.camera = cv2.VideoCapture(source)
            self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            if not self.camera.isOpened():
                raise RuntimeError(f"Could not open webcam source {source}")

    def read(self):
        """Return (success, frame); frame is always an OpenCV BGR image."""
        if self.use_picamera:
            rgb_frame = self.camera.capture_array()
            frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2BGR)
            return True, frame

        ok, frame = self.camera.read()
        return ok, frame

    def release(self):
        if self.camera is None:
            return
        if self.use_picamera:
            self.camera.stop()
        else:
            self.camera.release()
