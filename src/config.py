"""
Shared config: paths, thresholds, class names. Centralized so every module
reads from one place instead of hardcoding values.
"""

WEIGHTS_DIR = "weights/"
DETECTION_CONF_THRESHOLD = 0.4
TRACK_MATCH_THRESHOLD = 0.8
CLASS_NAMES = ["person"]  # TODO: extend as needed (e.g. hard_hat, vest, forklift)
