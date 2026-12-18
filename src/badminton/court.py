"""Map image pixels to court metres. Phase 2.

A homography fitted on the four court corners turns any point on the floor into
metres on a 13.4 m x 6.1 m court. Only points on the floor map correctly, so use
each player's feet: the bottom-centre of their box.
"""


def fit_court(corners_px, length_m=13.4, width_m=6.1):
    """Return the 3x3 homography from four clicked corner pixels to court metres."""
    raise NotImplementedError


def feet_position(box):
    """Bottom-centre of a player box (x1, y1, x2, y2), in pixels."""
    raise NotImplementedError


def to_court(point_px, homography):
    """One pixel point -> (x_m, y_m) on the court."""
    raise NotImplementedError
