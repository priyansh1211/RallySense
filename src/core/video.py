"""Read and write video. Phase 1."""


def read_frames(path):
    """Yield (frame_index, frame) for each frame of a video file. Frames are BGR images."""
    raise NotImplementedError


def video_fps(path):
    """Frames per second of the video file, needed later to turn distances into speeds."""
    raise NotImplementedError


def write_video(frames, path, fps):
    """Save frames as a video file, e.g. the annotated output."""
    raise NotImplementedError
