# Test Plan

Tiered test cases, filled in as each module is built. Findings logged to
KNOWN_LIMITATIONS.md as they're discovered, not retroactively.

## Tier 1 — Detection
- [ ] Single person, clear frame, good lighting
- [ ] Multiple people, partial occlusion
- [ ] Low-light / night footage

## Tier 2 — Tracking
- [ ] Single track through full clip
- [ ] Track ID persistence across brief occlusion
- [ ] Track reset between sessions (no stale IDs)

## Tier 3 — Event logic
- [ ] Restricted-zone entry, single subject
- [ ] Fall detection
- [ ] Unattended object

## Tier 4 — Agent triage
- [ ] Correct severity classification on known event types
- [ ] Escalation decision matches expected outcome
- [ ] Tool-call correctness (no hallucinated tool args)

## Tier 5 — End-to-end
- [ ] Full pipeline on 1080p clip, real-time latency check
- [ ] ONNX-exported model matches PyTorch output within tolerance
