"""FastAPI service: upload a video, get stats and a report back. Phase 4.

Endpoints to build:
    GET  /health          is the service up?
    POST /analyse         upload a video; returns a job id at once (videos take minutes)
    GET  /results/{id}    stats and report when the job is done
"""
