"""
Temporal event logic — Week 5-6.

Watches tracked trajectories over time and flags anomalous events: falls,
restricted-zone entry, unattended objects, etc.

Start rule-based (simplest to reason about and demo). Optionally extend with
a prediction-error anomaly model if time allows.

Design decision note (fill in once implemented):
- Rule-based vs learned anomaly detection, and why.
- Reference (if learned approach used): Liu et al., Future Frame Prediction
  for Anomaly Detection (2018).
"""

from typing import List, Dict, Any


class EventLogic:
    def __init__(self, restricted_zones: List[Any] = None):
        self.restricted_zones = restricted_zones or []
        self.track_history = {}  # track_id -> list of past positions

    def update(self, tracks) -> List[Dict[str, Any]]:
        """
        Args:
            tracks: active tracks from Tracker.update()

        Returns:
            List of flagged events, e.g.:
            [{"type": "restricted_zone_entry", "track_id": 4, "frame": 812,
              "confidence": 0.9}, ...]
        """
        raise NotImplementedError
