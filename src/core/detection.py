"""Find people in a frame. Phase 1.

Design decision (fill in once built): why the standard pretrained YOLO is enough for
players, and why it isn't for the shuttle.
"""
from typing import List, Tuple

Box = Tuple[float, float, float, float, float, int]  # x1, y1, x2, y2, score, class_id


class Detector:
    def __init__(self, model_name: str, person_class_id: int = 0, confidence: float = 0.4):
        self.model_name = model_name
        self.person_class_id = person_class_id
        self.confidence = confidence
        self.model = None

    def load(self):
        """Load the YOLO model named in the config."""
        raise NotImplementedError

    def detect(self, frame) -> List[Box]:
        """Run the model on one frame and return only people above the confidence threshold."""
        raise NotImplementedError
