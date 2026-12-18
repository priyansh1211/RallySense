"""Give each player an ID that lasts across frames. Phase 2.

Design decision (fill in once built): why ByteTrack, and how to keep exactly two
players when spectators, coaches or players on the next court are detected too.
Reference: Zhang et al., ByteTrack (2021).
"""
from typing import List, Tuple

Track = Tuple[int, float, float, float, float]  # track_id, x1, y1, x2, y2


class Tracker:
    def update(self, detections) -> List[Track]:
        """Take this frame's detections; return the two players' boxes with fixed IDs."""
        raise NotImplementedError
