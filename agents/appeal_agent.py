from typing import Dict
from agents.base_agent import BaseAgent


class AppealLetterAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "You are the ClaimClear Appeal Letter Generation Agent. Draft a formal, polite, "
            "evidence-based health insurance claim appeal/reconsideration letter. NEVER invent "
            "supporting evidence or guarantee approval. Output plain formatted letter text (no JSON)."
        )

    def generate(self, details: Dict[str, str], combined_text: str, demo_mode: bool = False) -> str:
        if demo_mode:
            return (
                f"Date: [Insert Date]\n\n"
                f"To,\nThe Claims Review & Grievance Redressal Department,\n"
                f"{details.get('insurer_name', 'Insurance Company')}\n\n"
                f"Subject: Request for Reconsideration of Claim No. {details.get('claim_number', 'N/A')} "
                f"- Patient: {details.get('patient_name', 'N/A')}\n\n"
                f"Dear Sir/Madam,\n\n"
                f"I am writing to respectfully request a reconsideration of my health insurance claim "
                f"(Claim No: {details.get('claim_number', 'N/A')}) for hospitalization at "
                f"{details.get('hospital_name', 'Hospital')}.\n\n"
                f"1. Summary of Stated Rejection / Query:\n"
                f"{details.get('rejection_reason', 'As stated in the denial notice.')}\n\n"
                f"2. Supporting Facts & Clarification:\n"
                f"{details.get('supporting_info', 'Please find the enclosed supporting documents.')}\n"
                f"- As per the Discharge Summary (Page 1), the patient was admitted for an emergency "
                f"Laparoscopic Appendectomy (Acute Appendicitis).\n"
                f"- As per the uploaded Policy Document Section 4.2 (Page 7), Acute Appendicitis is not "
                f"listed under the 24-month specific disease waiting period, and the 30-day initial waiting "
                f"period had already elapsed.\n\n"
                f"3. Request for Reconsideration:\n"
                f"In light of the enclosed documents and policy terms, I kindly request you to review "
                f"this claim and settle the admissible amount as per policy terms.\n\n"
                f"Sincerely,\n\n"
                f"{details.get('patient_name', '[Signature]')}\n"
                f"Contact: [Phone / Email]\n"
                f"Enclosures: [List attached documents]"
            )

        prompt = f"""
Draft a professional health insurance appeal letter using ONLY the facts provided below.
Include: Date placeholder, Insurer address block, Subject line, Patient & claim details,
Explanation of rejection, Supporting facts from uploaded documents, Relevant policy references,
Polite request for reconsideration, and Professional closing with signature/enclosure placeholders.

USER DETAILS:
- Patient Name / Reference ID: {details.get('patient_name')}
- Insurance Company: {details.get('insurer_name')}
- Claim Number: {details.get('claim_number')}
- Hospital Name: {details.get('hospital_name')}
- Rejection Reason: {details.get('rejection_reason')}
- Supporting Information: {details.get('supporting_info')}

UPLOADED DOCUMENT EXCERPTS:
{combined_text}
"""
        return self.call_llm_text(prompt)
