from typing import Any, Dict
from agents.base_agent import BaseAgent
from demo_data import DEMO_ANALYSIS


class PolicyAnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are the ClaimClear Policy Analysis Agent. Review uploaded health insurance policy "
            "documents against the submitted claim documents. Identify coverage conditions, exclusions, "
            "waiting periods, limits/sub-limits, and missing or unclear information."
        )

    def analyze(self, combined_text: str, demo_mode: bool = False) -> Dict[str, Any]:
        if demo_mode:
            return DEMO_ANALYSIS["policy"]
        prompt = f"""
Analyze the following documents and return JSON with this exact schema:
{{
  "overall_status": "Covered | Partially Covered - Needs Human Review | Likely Excluded | Insufficient Data",
  "verified_facts": ["fact with source document and [Page X]"],
  "exclusions_and_limits": ["limit or exclusion with source and [Page X]"],
  "waiting_period_check": "clear assessment of waiting periods",
  "missing_or_unclear": ["missing policy pages or unclear clauses"],
  "ai_suggestions": ["actionable suggestion marked for human review"]
}}

DOCUMENTS:
{combined_text}
"""
        return self.call_llm_json(prompt)
