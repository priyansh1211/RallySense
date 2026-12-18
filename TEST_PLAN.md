# Test Plan

Filled in as each module is built. Findings go to KNOWN_LIMITATIONS.md when found,
not afterwards.

## Phase 1: Detection
- [ ] Both players found in a clear frame
- [ ] Players at the far baseline (small in the image) still found
- [ ] Spectators and players on the next court: what gets detected?

## Phase 2: Tracking and court
- [ ] Both players keep their IDs through a full rally
- [ ] IDs survive players crossing behind each other near the net
- [ ] A point on the net line maps to 6.7 m from the baseline

## Phase 3: Stats and evaluation
- [ ] Detection recall on 200 hand-labelled frames
- [ ] ID switches counted over one full game
- [ ] Peak speed checked against a sprint timed by hand

## Phase 4: API
- [ ] Upload a clip, get stats JSON back
- [ ] Long video does not time out the request
- [ ] Bad input (not a video, no court visible) gives a clear error

## Phase 5: Report
- [ ] Report mentions only numbers present in stats.json
