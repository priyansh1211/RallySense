"""Box geometry used by detection and tracking. Phase 1.

Paste your own yolo_to_xyxy() and iou() from bounding_box.py here, then write nms().
Boxes are (x1, y1, x2, y2) in pixels: top-left and bottom-right corners.
"""


def yolo_to_xyxy(box, img_w, img_h):
    """(x_center, y_center, width, height), all 0-1 -> (x1, y1, x2, y2) in pixels."""
    raise NotImplementedError("paste from bounding_box.py")


def iou(box_a, box_b):
    """Overlap of two boxes: intersection area / union area, from 0 to 1."""
    raise NotImplementedError("paste from bounding_box.py")


def nms(boxes, scores, iou_threshold):
    """Keep the best box for each object; drop boxes that overlap a better one too much.

    Takes:   boxes (list of x1, y1, x2, y2), scores (same length), iou_threshold (0-1)
    Returns: indexes of the boxes to keep, highest score first
    """
    raise NotImplementedError("phase 1: write this yourself")
