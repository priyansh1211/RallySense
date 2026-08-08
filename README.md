# RallySense

Real-time site safety and anomaly detection system. Watches a video feed, tracks people and objects
across frames, flags unusual events (falls, restricted-zone entry, unattended objects), and uses an
AI agent to triage each flagged event — deciding severity, writing a human-readable incident summary,
and deciding whether to escalate — rather than just surfacing raw detections on a dashboard.

## Status
🚧 Scaffolding stage. No modules implemented yet. Build order below.

## Pipeline
```
video feed -> detection (YOLO) -> tracking (ByteTrack) -> temporal event logic
           -> agent triage (reasoning + tool calling) -> dashboard
           -> ONNX export + latency benchmarking -> Docker + HF Spaces deployment
```

## Build order
1. `src/detection.py` — object/person detection
2. `src/tracking.py` — multi-object tracking (identity persistence across frames)
3. `src/event_logic.py` — temporal rules / anomaly flagging over tracked trajectories
4. `src/agent.py` — LLM-based triage agent (reasoning + tool calling over flagged events)
5. `dashboard/app.py` — Streamlit dashboard
6. `src/export_onnx.py` — ONNX export + latency benchmarking
7. Docker + Hugging Face Spaces deployment

## Design decisions
(One-line notes per paper/technique referenced, added as each module is built.)

- Detection:
- Tracking:
- Event logic:
- Agent:

## Setup
```bash
pip install -r requirements.txt --break-system-packages
python download_weights.py
```

## Known limitations
See `KNOWN_LIMITATIONS.md` (populated iteratively during testing, not aspirationally).
