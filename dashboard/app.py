"""
Streamlit dashboard — Week 9.

Displays live/uploaded video feed with detection + tracking overlays,
a feed of flagged events, and the agent's triage summaries.
"""

import streamlit as st

st.set_page_config(page_title="RallySense", layout="wide")
st.title("RallySense — Real-time Site Safety Monitoring")

st.info("Dashboard not yet wired to pipeline. Build order: detection -> tracking "
        "-> event_logic -> agent -> this dashboard.")

# TODO: video upload / feed selector
# TODO: display detection + tracking overlay
# TODO: display flagged events feed with agent triage summaries
# TODO: severity filter, escalation log
