"""The frame loop that connects everything. Grows phase by phase.

Phase 1: read frames -> detect players -> draw boxes -> save video.
Phase 2: add tracking and court mapping.
Phase 3: add stats, written to outputs/stats.json.
"""


def run(source, config_path):
    """Process one video with the settings in config_path. Writes results to outputs/."""
    raise NotImplementedError
