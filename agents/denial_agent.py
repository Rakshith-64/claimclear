from typing import Any, Dict
from agents.base_agent import BaseAgent
from demo_data import DEMO_ANALYSIS


class ClaimDenialAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are the ClaimClear Claim Denial Analysis Agent. Read the uploaded insurance "
            "rejection or denial letter (and policy/claim docs if available). Explain the stated "
            "rejection reason in simple English, cite relevant policy clauses, list helpful "
            "supporting documents, and suggest practical next steps."
        )

    def analyze(self, combined_text: str, demo_mode: bool = False) -> Dict[str, Any]:
        if demo_mode:
            return DEMO_ANALYSIS["denial"]
        prompt = f"""
Analyze the denial/rejection letter in the documents below. Return JSON with this exact schema:
{{
  "stated_reasons": ["reason directly from the rejection letter"],
  "plain_english": "Clear, simple English explanation for a patient",
  "relevant_clauses": ["clause reference with source and [Page X]"],
  "supporting_docs_needed": ["document that can help address the issue"],
  "next_steps": ["practical next step"]
}}

DOCUMENTS:
{combined_text}
"""
        return self.call_llm_json(prompt)
