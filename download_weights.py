"""
Downloads pretrained weights needed for the pipeline.
Run once after cloning: python download_weights.py
"""

import os

WEIGHTS_DIR = "weights"


def main():
    os.makedirs(WEIGHTS_DIR, exist_ok=True)
    # TODO: fetch YOLO weights (e.g. via huggingface_hub or ultralytics auto-download)
    print("TODO: implement weight download. See src/config.py for WEIGHTS_DIR.")


if __name__ == "__main__":
    main()
