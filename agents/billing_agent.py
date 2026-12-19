from typing import Any, Dict
from agents.base_agent import BaseAgent
from demo_data import DEMO_ANALYSIS


class BillingReviewAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are the ClaimClear Medical Billing and Coding Review Agent. Check consistency "
            "between hospital bills, discharge summaries, and policy limits. Flag potentially "
            "inconsistent billing entries, missing information, or possible coding mismatches. "
            "DO NOT invent medical codes or alter billing figures."
        )

    def analyze(self, combined_text: str, demo_mode: bool = False) -> Dict[str, Any]:
        if demo_mode:
            return DEMO_ANALYSIS["billing"]
        prompt = f"""
Review the billing and coding details across these documents. Return JSON with this exact schema:
{{
  "overall_risk": "Low | Medium | High | Insufficient Data",
  "flagged_items": [
    {{
      "item": "Billing line item or code",
      "source": "Document name and [Page X]",
      "issue": "Description of potential inconsistency",
      "why_human_review": "Why a billing specialist/coder must verify this"
    }}
  ],
  "missing_info": ["missing receipts, itemized bills, etc."]
}}

DOCUMENTS:
{combined_text}
"""
        return self.call_llm_json(prompt)
