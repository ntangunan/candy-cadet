"""Camera input from Raspberry Pi Camera Module."""

import cv2
from picamera2 import Picamera2


class Camera:
    def __init__(self, width=640, height=480, use_picamera=True):
        self.camera = Picamera2()

        config = self.camera.create_video_configuration(
            main={"size": (width, height), "format": "RGB888"}
        )

        self.camera.configure(config)
        self.camera.start()

    def read(self):
        # rgb to bgr not needed because Picamera2's RGB888 output 
        # is already arranged in BGR byte order which is what OpenCV expects
        # rgb_frame = self.camera.capture_array()
        # frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2BGR)
        # return True, frame

        frame = self.camera.capture_array()
        return True, frame

    def release(self):
        if self.camera is not None:
            self.camera.stop()