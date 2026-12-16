# Candy Cadet CV Starter: Basic Object Detection

A small Python prototype for testing the computer-vision pipeline before
connecting it to candy-cadet's robot-control and decision-making systems.

## What it does

1. Reads frames from a USB webcam or Raspberry Pi Camera Module.
2. Sends each frame to a pretrained YOLO11n object-detection model.
3. Receives class labels, confidence scores, and bounding boxes.
4. Draws each bounding box and its center point on the live video.
5. Prints structured detection information to the terminal.

The initial YOLO model recognizes common COCO objects (for example, cup,
bottle, bowl, and spoon). It will **not automatically recognize specific things**. Those will require a custom
dataset/model later.

## Project structure

```text
computer_vision/
|── __init__.py
│── camera.py
│── config.py
│── detection.py
│── detector.py
│── main.py
│── visualizer.py
├── requirements.txt
└── README.md
```

## Setup: Mac / Linux / USB webcam

Use Python 3.10 or 3.11 for a straightforward starting point.

```bash
cd computer_vision
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m computer_vision.main
```

On first run, Ultralytics downloads the `yolo11n.pt` model weights. Keep an
internet connection available for this first download.

If your webcam is not camera 0:

```bash
python -m computer_vision.main --camera 1
```

## Setup: Raspberry Pi 5 + Pi Camera Module

Install Picamera2 through Raspberry Pi OS packages (rather than pip):

```bash
sudo apt update
sudo apt install -y python3-picamera2 python3-opencv python3-venv
```

Create a virtual environment that can see system-installed Picamera2:

```bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install ultralytics
```

To view live camera footage with streaming to port 5000 run:

```bash
python -m computer_vision.stream
```

To view live camera footage with object detection and streaming to port 5001 run:

```bash
python -m computer_vision.main
```

**Note:** Ultralytics/PyTorch inference on a Pi 5 CPU can be slow. This is a
functional baseline for learning and pipeline validation, not a promise of
real-time performance. The detector is isolated in `detector.py` so it can
later be replaced with a Hailo / Raspberry Pi AI HAT implementation.

## Useful tuning options

```bash
python -m computer_vision.main --confidence 0.60
python -m computer_vision.main --image-size 320
python -m computer_vision.main --model path/to/your_model.pt
```

- `--confidence`: minimum confidence score for a detection.
- `--image-size`: inference image size. Smaller can be faster but may miss
  smaller objects.
- `--model`: model weights path.

## How the pipeline works

```text
Camera
  |
  v
camera.py       acquires a frame
  |
  v
detector.py     runs object detection
  |
  v
detection.py    represents each detection
  |
  +----> visualizer.py   draws boxes/labels/centers
  |
  +----> main.py         prints structured results
```

## Important limitation: pixel position is not physical position

`Detection.center` is the center of a bounding box in **image pixels**. It is
not a 3D coordinate and cannot directly tell the robot how far away an object
is or where it is in the robot's coordinate frame.