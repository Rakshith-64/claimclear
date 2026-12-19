from typing import Any, Dict, List
from agents.base_agent import BaseAgent
from config import REQUIRED_STANDARD_DOCS
from demo_data import DEMO_ANALYSIS


class DocumentVerificationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are the ClaimClear Document Verification Agent. Check completeness of health "
            "insurance claim documents. Classify each item as Green (Received), Yellow "
            "(Needs Verification / Needs Correction), or Red (Missing)."
        )

    def analyze(
        self, uploaded_types: List[str], combined_text: str, demo_mode: bool = False
    ) -> Dict[str, Any]:
        if demo_mode:
            return DEMO_ANALYSIS["documents"]
        prompt = f"""
Standard required documents: {REQUIRED_STANDARD_DOCS}
Currently uploaded document types: {uploaded_types}

Inspect the document contents for missing signatures, missing itemized break-ups, or referenced
reports that were not uploaded. Return JSON with this exact schema:
{{
  "summary": "1-2 sentence overview",
  "items": [
    {{
      "document": "Document Name",
      "status": "Green | Yellow | Red",
      "state": "Received | Missing | Needs Verification | Needs Correction",
      "note": "Brief reason citing source/page if applicable"
    }}
  ]
}}

DOCUMENTS:
{combined_text}
"""
        return self.call_llm_json(prompt)
