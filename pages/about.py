import streamlit as st
from config import APP_NAME, DISCLAIMER_TEXT


def render():
    st.markdown(f"<h1 class='cc-title'>About {APP_NAME}</h1>", unsafe_allow_html=True)
    st.write(
        "**ClaimClear** is an AI-powered health insurance claim pre-check and appeal assistant "
        "built with Python, Streamlit, Google Gemini, PyMuPDF, and SQLite. It is designed to help "
        "patients, hospital billing teams, and TPA desks reduce avoidable claim rejections."
    )

    st.markdown("### Multi-Agent Architecture")
    st.markdown(
        """
        1. **Policy Analysis Agent** — Checks coverage conditions, waiting periods, exclusions, and sub-limits.
        2. **Document Verification Agent** — Flags received, missing, or incomplete documents (Green / Yellow / Red).
        3. **Billing & Coding Review Agent** — Highlights potential billing inconsistencies for human review.
        4. **Claim Denial Analysis Agent** — Translates rejection letters into plain English with next steps.
        5. **Appeal Letter Generation Agent** — Drafts editable, evidence-based reconsideration letters.
        6. **ClaimClear Orchestrator** — Coordinates all five agents and returns structured outputs.
        """
    )

    st.markdown("### Privacy & Safety")
    st.markdown(
        """
        - Uploaded medical documents remain strictly in session memory and are never saved to disk by default.
        - SQLite stores only claim reference metadata, analysis summaries, and appeal drafts.
        - Human review and explicit approval are required before downloading an appeal PDF.
        - No automatic submission to insurance portals.
        """
    )
    st.warning(DISCLAIMER_TEXT)
