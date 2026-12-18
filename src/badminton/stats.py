"""Turn court positions over time into match stats. Phase 3."""


def distance_covered(positions_m):
    """Total metres moved, from a list of (x_m, y_m) positions, one per frame."""
    raise NotImplementedError


def speeds(positions_m, fps):
    """Speed in metres per second between frames. Expect noise: smooth before reporting a peak."""
    raise NotImplementedError


def coverage_heatmap(positions_m, cell_m=0.5):
    """Grid over the court counting how long the player spent in each cell."""
    raise NotImplementedError
