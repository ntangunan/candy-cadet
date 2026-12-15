"""Small data structure shared by the detector and visualizer."""

from dataclasses import dataclass


@dataclass
class Detection:
    class_id: int
    label: str
    confidence: float
    # Pixel coordinates in the original camera frame: left, top, right, bottom.
    bbox: tuple[int, int, int, int]

    @property
    def center(self) -> tuple[int, int]:
        left, top, right, bottom = self.bbox
        return ((left + right) // 2, (top + bottom) // 2)
