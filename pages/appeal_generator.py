import streamlit as st
from agents.orchestrator import ClaimClearOrchestrator
from database import save_appeal
from utils.report_generator import generate_appeal_pdf


def render():
    st.markdown("<h1 class='cc-title'>AI Appeal Letter Generator</h1>", unsafe_allow_html=True)
    st.caption("Generates an editable draft. Review and approve carefully before sending.")

    meta = st.session_state.get("claim_meta", {})
    denial = st.session_state.get("analysis_results", {}).get("denial", {})
    default_reason = "; ".join(denial.get("stated_reasons", [])) if denial else ""
    docs = st.session_state.get("documents", {})
    demo_mode = st.session_state.get("demo_mode", False)

    with st.form("appeal_form"):
        c1, c2 = st.columns(2)
        patient_name = c1.text_input("Patient Name or Reference ID", value=meta.get("patient_alias", ""))
        insurer_name = c2.text_input("Insurance Company Name", value=meta.get("insurer_name", ""))
        claim_number = c1.text_input("Claim Number", value=meta.get("claim_ref", ""))
        hospital_name = c2.text_input("Hospital Name", value=meta.get("hospital_name", ""))
        rejection_reason = st.text_area("Rejection Reason", value=default_reason, height=80)
        supporting_info = st.text_area(
            "Relevant Supporting Information",
            placeholder="e.g., Enclosing itemized pharmacy bill, USG report, and signed Claim Form Part B.",
            height=90,
        )
        submitted = st.form_submit_button("Generate Appeal Draft", type="primary")

    if submitted:
        try:
            with st.spinner("Drafting appeal letter..."):
                details = {
                    "patient_name": patient_name,
                    "insurer_name": insurer_name,
                    "claim_number": claim_number,
                    "hospital_name": hospital_name,
                    "rejection_reason": rejection_reason,
                    "supporting_info": supporting_info,
                }
                draft = ClaimClearOrchestrator().run_appeal_generation(details, docs, demo_mode=demo_mode)
                st.session_state.appeal_draft = draft
                st.session_state.appeal_meta = details
        except Exception as exc:
            st.error(str(exc))

    if st.session_state.get("appeal_draft"):
        st.markdown("### Edit & Approve Appeal Letter")
        edited = st.text_area("Appeal Letter Draft", value=st.session_state.appeal_draft, height=360)
        st.session_state.appeal_draft = edited

        approved = st.checkbox(
            "I have reviewed this letter for accuracy and approve it for manual submission. "
            "(ClaimClear does not send appeals automatically.)"
        )

        col1, col2 = st.columns(2)
        if col1.button("Save Draft to History"):
            am = st.session_state.get("appeal_meta", {})
            save_appeal(
                am.get("claim_number", "UNKNOWN"),
                am.get("insurer_name", ""),
                am.get("rejection_reason", ""),
                edited,
                approved_by_human=approved,
            )
            st.success("Appeal draft saved to SQLite database.")

        if approved:
            pdf_bytes = generate_appeal_pdf(edited, claim_number or "CLAIM")
            col2.download_button(
                "Download Appeal Letter (PDF)",
                data=pdf_bytes,
                file_name=f"Appeal_{claim_number or 'Claim'}.pdf",
                mime="application/pdf",
            )
        else:
            col2.info("Check the human approval box above to unlock PDF download.")
