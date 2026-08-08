"""
Tracking module — Week 3-4.

Wraps ByteTrack to persist identities across frames given per-frame detections
from detection.py.

Design decision note (fill in once implemented):
- Why ByteTrack over DeepSORT for this use case.
- Reference: Zhang et al., ByteTrack (2021).
"""

from typing import List, Tuple


class Tracker:
    def __init__(self, track_thresh: float = 0.5, match_thresh: float = 0.8):
        self.track_thresh = track_thresh
        self.match_thresh = match_thresh
        self.tracks = {}  # TODO: track_id -> track state

    def update(self, detections: List[Tuple[float, float, float, float, float, int]]):
        """
        Args:
            detections: per-frame detections from Detector.detect()

        Returns:
            List of active tracks with persistent IDs:
            [(track_id, x1, y1, x2, y2, class_id), ...]
        """
        raise NotImplementedError

    def reset(self):
        """Clear all track state. Call between video sessions to avoid stale-ID bugs
        (see ShotMask BUG-1 / BUG-3 for why this matters)."""
        self.tracks = {}
