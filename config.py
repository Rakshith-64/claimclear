import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "ClaimClear"
APP_TAGLINE = "AI Health Insurance Claim Pre-check & Appeal Assistant"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
DB_PATH = os.path.join(os.path.dirname(__file__), "claimclear.db")
LOGO_PATH = os.path.join(os.path.dirname(__file__), "assets", "logo.png")

DOCUMENT_TYPES = [
    "Health Insurance Policy",
    "Hospital Bill",
    "Discharge Summary",
    "Prescription",
    "Diagnostic Report",
    "Claim Form",
    "Insurance Rejection Letter",
]

REQUIRED_STANDARD_DOCS = [
    "Health Insurance Policy",
    "Hospital Bill",
    "Discharge Summary",
    "Prescription",
    "Diagnostic Report",
    "Claim Form",
]

DISCLAIMER_TEXT = (
    "Disclaimer: ClaimClear is an AI-assisted preparation tool for informational purposes only. "
    "It does not provide legal, medical, or insurance advice, does not submit claims automatically, "
    "and does not guarantee insurance approval. All findings and appeal letters must be reviewed "
    "and approved by a qualified human before submission."
)

SYSTEM_SAFETY_RULES = """
STRICT SAFETY & ACCURACY RULES:
1. NEVER fabricate insurance policy clauses, exclusions, or sub-limits.
2. NEVER invent medical facts, diagnoses, or billing/ICD/CPT codes.
3. NEVER assume a treatment is covered unless the provided policy text explicitly supports it.
4. Clearly separate VERIFIED FACTS (from documents) from AI SUGGESTIONS (for human review).
5. Cite the source document name and [Page X] whenever available.
6. Mark uncertain, ambiguous, or missing details as 'Needs Human Review'.
7. Never guarantee that a claim or appeal will be approved.
8. Return ONLY valid JSON matching the requested schema. No markdown fences around JSON.
"""
