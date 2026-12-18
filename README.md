# RallySense

Turns a phone video of a badminton game into a report a player or coach can act on:
how far each player ran, how fast they moved, where they stood, and which parts of
the court they left open.

## Why

A coach can't watch every game of every club player, and professional analytics tools
are built for broadcast matches. RallySense works from one phone on a tripod behind
the baseline.

## Status

🚧 Being rebuilt for badminton (December 2026). No module is implemented yet.
Each file in `src/` says what it will take in and give out.

| Phase | What | Target |
|---|---|---|
| 1. Foundations | NMS from scratch, player detection, reading video | Dec 27, 2026 |
| 2. Tracking and court | Two stable player IDs, pixels to court metres | Jan 10, 2027 |
| 3. Stats and evaluation | Distance, speed, heatmap; accuracy on hand-labelled frames | Jan 24, 2027 |
| 4. API | FastAPI in Docker, tests on every push | Jan 31, 2027 |
| 5. Report and deploy | Coach's report from the stats, public demo | Feb 14, 2027 |

Later: shuttle tracking, shots per rally, smash speed estimate, footwork.

## How it fits together

```
video file -> detection (YOLO, people only) -> tracking (ByteTrack, two players)
           -> court mapping (pixels to metres) -> stats (distance, speed, heatmap)
           -> outputs/stats.json -> coach's report (Claude reads the stats only)

api/app.py runs the whole chain for each uploaded video.
dashboard/app.py is the demo page; it calls the API and never runs the model itself.
```

## Layout

```
main.py                   run on a video: python main.py --source game.mp4
config/badminton.yaml     court corners, frame rate, detection settings
src/core/                 sport-neutral: boxes, video, detection, tracking, pipeline
src/badminton/            court mapping and stats
src/report.py             coach's report from the stats
api/app.py                FastAPI service
dashboard/app.py          Streamlit demo page
tests/                    one test file per module
```

## Design decisions

Added as each module is built, one line each with the reason.

## Footage

Development and the public demo use my own recorded games, filmed with the players'
permission. No broadcast footage is stored in or published from this repo.

## Licence

AGPL-3.0, matching Ultralytics YOLO, which this project builds on.
