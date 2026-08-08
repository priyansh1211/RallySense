"""
Agent triage layer — Week 7-8. This is the project's differentiator.

Consumes flagged events from event_logic.py and reasons over them:
decides severity, writes a human-readable incident summary, decides whether
to escalate, and can call tools (query historical incident context, send an
alert, etc.) rather than just surfacing raw detections.

Design decision note (fill in once implemented):
- ReAct-style reasoning-then-acting loop.
- Reference: Yao et al., ReAct: Synergizing Reasoning and Acting in Language
  Models (2022).
- Reference (tool-calling design): Schick et al., Toolformer (2023).
"""

from typing import Dict, Any, List


TOOLS = [
    # TODO: define tool schemas, e.g. query_incident_history, send_escalation_alert
]


class TriageAgent:
    def __init__(self, model: str = "claude-sonnet-4-6"):
        self.model = model

    def triage(self, event: Dict[str, Any]) -> Dict[str, Any]:
        """
        Args:
            event: a single flagged event from EventLogic.update()

        Returns:
            {
              "severity": "low" | "medium" | "high",
              "summary": "human-readable incident description",
              "escalate": bool,
              "tool_calls": [...]  # any tools invoked during reasoning
            }
        """
        raise NotImplementedError

    def _call_tool(self, tool_name: str, args: Dict[str, Any]):
        """TODO: dispatch to the appropriate tool function."""
        raise NotImplementedError
