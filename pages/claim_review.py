import streamlit as st
from agents.orchestrator import ClaimClearOrchestrator
from config import DOCUMENT_TYPES
from database import save_claim
from demo_data import DEMO_DOCUMENTS, DEMO_METADATA
from utils.document_processor import process_uploaded_file


def render():
    st.markdown("<h1 class='cc-title'>New Claim Review & Upload</h1>", unsafe_allow_html=True)
    st.caption("Uploaded documents stay in temporary session memory and are never saved to disk by default.")

    demo_mode = st.session_state.get("demo_mode", False)

    if demo_mode:
        if st.button("Load Sample Demo Claim & Documents", type="primary"):
            st.session_state.documents = dict(DEMO_DOCUMENTS)
            st.session_state.claim_meta = dict(DEMO_METADATA)
            st.success("Loaded fictional demo claim (CLM-2026-DEMO-104) with 4 sample documents.")

    meta = st.session_state.setdefault("claim_meta", {})
    with st.expander("1. Claim & Patient Details (Use ID/Alias for Privacy)", expanded=True):
        c1, c2 = st.columns(2)
        claim_ref = c1.text_input("Claim Reference ID", value=meta.get("claim_ref", "CLM-2026-001"))
        patient_alias = c2.text_input("Patient Name or ID", value=meta.get("patient_alias", ""))
        insurer_name = c1.text_input("Insurance Company", value=meta.get("insurer_name", ""))
        hospital_name = c2.text_input("Hospital Name", value=meta.get("hospital_name", ""))
        st.session_state.claim_meta = {
            "claim_ref": claim_ref,
            "patient_alias": patient_alias,
            "insurer_name": insurer_name,
            "hospital_name": hospital_name,
        }

    st.markdown("### 2. Upload Insurance Documents")
    col_type, col_file = st.columns([1, 2])
    doc_type = col_type.selectbox("Document Category", DOCUMENT_TYPES)
    uploaded = col_file.file_uploader("Upload PDF, JPG, JPEG, or PNG", type=["pdf", "jpg", "jpeg", "png"])

    if uploaded and st.button("Extract & Attach Document"):
        with st.spinner(f"Extracting text from {uploaded.name}..."):
            processed = process_uploaded_file(uploaded, demo_mode=demo_mode)
            st.session_state.documents[doc_type] = processed
            st.success(f"Attached **{doc_type}**: `{uploaded.name}` ({processed['size_kb']} KB)")

    docs = st.session_state.get("documents", {})
    if docs:
        st.markdown("### 3. Attached Documents (Session Only)")
        for dtype, info in list(docs.items()):
            with st.expander(f"{dtype} — {info['filename']}"):
                st.text_area("Extracted Text Preview", info["text"], height=140, key=f"prev_{dtype}")
                if st.button(f"Remove {dtype}", key=f"rm_{dtype}"):
                    del st.session_state.documents[dtype]
                    st.rerun()

        st.markdown("---")
        if st.button("Run Full AI Pre-check", type="primary"):
            if not claim_ref.strip() or not patient_alias.strip():
                st.error("Please enter both Claim Reference ID and Patient Name/ID.")
                return
            try:
                with st.spinner("Running Policy, Document, and Billing AI agents..."):
                    orch = ClaimClearOrchestrator()
                    results = orch.run_full_precheck(docs, demo_mode=demo_mode)
                    st.session_state.analysis_results = results

                    has_red = any(i.get("status") == "Red" for i in results["documents"].get("items", []))
                    status = "Needs Attention" if has_red or results["billing"].get("overall_risk") != "Low" else "Reviewed"
                    save_claim(claim_ref, patient_alias, insurer_name, hospital_name, status, len(docs), results)
                st.success("Full pre-check complete and summary saved to Claim History! Explore each tab in the sidebar.")
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")
    else:
        st.info("Upload at least one document above to run the AI pre-check.")
