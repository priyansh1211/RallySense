"""
Detection module — Week 1-2.

Wraps a YOLO model to detect people/objects per frame.

Design decision note (fill in once implemented):
- Which YOLO variant, and why (speed vs accuracy tradeoff for real-time site footage).
- Reference: Bochkovskiy et al., YOLOv4 (or current YOLO version paper).
"""

from typing import List, Tuple


class Detector:
    def __init__(self, weights_path: str, conf_threshold: float = 0.4):
        """
        Args:
            weights_path: path to YOLO weights (see download_weights.py)
            conf_threshold: minimum confidence to keep a detection
        """
        self.weights_path = weights_path
        self.conf_threshold = conf_threshold
        self.model = None  # TODO: load model

    def load(self):
        """TODO: load YOLO model from self.weights_path."""
        raise NotImplementedError

    def detect(self, frame) -> List[Tuple[float, float, float, float, float, int]]:
        """
        Run detection on a single frame.

        Returns:
            List of (x1, y1, x2, y2, confidence, class_id) tuples.
        """
        raise NotImplementedError
