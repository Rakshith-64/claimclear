from typing import Any, Dict
from agents.policy_agent import PolicyAnalysisAgent
from agents.document_agent import DocumentVerificationAgent
from agents.billing_agent import BillingReviewAgent
from agents.denial_agent import ClaimDenialAgent
from agents.appeal_agent import AppealLetterAgent
from utils.document_processor import combine_documents_text


class ClaimClearOrchestrator:
    """Central coordinator managing all specialized ClaimClear AI agents."""

    def __init__(self):
        self.policy_agent = PolicyAnalysisAgent()
        self.document_agent = DocumentVerificationAgent()
        self.billing_agent = BillingReviewAgent()
        self.denial_agent = ClaimDenialAgent()
        self.appeal_agent = AppealLetterAgent()

    def run_policy_check(self, documents: Dict[str, Any], demo_mode: bool = False) -> Dict[str, Any]:
        return self.policy_agent.analyze(combine_documents_text(documents), demo_mode=demo_mode)

    def run_document_check(self, documents: Dict[str, Any], demo_mode: bool = False) -> Dict[str, Any]:
        return self.document_agent.analyze(
            list(documents.keys()), combine_documents_text(documents), demo_mode=demo_mode
        )

    def run_billing_review(self, documents: Dict[str, Any], demo_mode: bool = False) -> Dict[str, Any]:
        return self.billing_agent.analyze(combine_documents_text(documents), demo_mode=demo_mode)

    def run_denial_analysis(self, documents: Dict[str, Any], demo_mode: bool = False) -> Dict[str, Any]:
        return self.denial_agent.analyze(combine_documents_text(documents), demo_mode=demo_mode)

    def run_appeal_generation(
        self, details: Dict[str, str], documents: Dict[str, Any], demo_mode: bool = False
    ) -> str:
        return self.appeal_agent.generate(details, combine_documents_text(documents), demo_mode=demo_mode)

    def run_full_precheck(self, documents: Dict[str, Any], demo_mode: bool = False) -> Dict[str, Any]:
        results = {
            "policy": self.run_policy_check(documents, demo_mode=demo_mode),
            "documents": self.run_document_check(documents, demo_mode=demo_mode),
            "billing": self.run_billing_review(documents, demo_mode=demo_mode),
        }
        if "Insurance Rejection Letter" in documents or demo_mode:
            results["denial"] = self.run_denial_analysis(documents, demo_mode=demo_mode)
        return results
