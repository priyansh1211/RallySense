"""Write a short coach's report from the stats. Phase 5.

Only stats.json goes to Claude, never video frames: smaller, cheaper, faster, and
nothing personal leaves the machine. The API key comes from the ANTHROPIC_API_KEY
environment variable, never from code.
"""


def write_report(stats: dict) -> str:
    """Return a few plain sentences a player could act on, based only on the numbers given."""
    raise NotImplementedError
