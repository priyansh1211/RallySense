"""Run RallySense on one video from the command line.

    python main.py --source game.mp4

Phase 1 goal: save the video with both players boxed.
"""
import argparse


def main():
    parser = argparse.ArgumentParser(description="Badminton stats from a video")
    parser.add_argument("--source", required=True, help="path to the video file")
    parser.add_argument("--config", default="config/badminton.yaml", help="settings file")
    args = parser.parse_args()

    from src.core import pipeline
    pipeline.run(args.source, args.config)


if __name__ == "__main__":
    main()
