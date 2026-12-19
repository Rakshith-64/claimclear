import streamlit as st
from agents.orchestrator import ClaimClearOrchestrator
from utils.report_generator import generate_checklist_csv


def render():
    st.markdown("<h1 class='cc-title'>Document Completeness Checker</h1>", unsafe_allow_html=True)
    docs = st.session_state.get("documents", {})
    demo_mode = st.session_state.get("demo_mode", False)

    if st.button("Check Document Completeness", type="primary"):
        if not docs:
            st.warning("Please upload documents in **New Claim Review** first.")
            return
        try:
            with st.spinner("Verifying required documents..."):
                res = ClaimClearOrchestrator().run_document_check(docs, demo_mode=demo_mode)
                st.session_state.analysis_results["documents"] = res
        except Exception as exc:
            st.error(str(exc))

    data = st.session_state.get("analysis_results", {}).get("documents")
    if not data:
        st.info("No checklist generated yet. Click **Check Document Completeness**.")
        return

    st.write(f"**Summary:** {data.get('summary', '')}")
    items = data.get("items", [])

    badge_map = {
        "Green": "status-green",
        "Yellow": "status-yellow",
        "Red": "status-red",
    }
    for item in items:
        css = badge_map.get(item.get("status", "Yellow"), "status-yellow")
        st.markdown(
            f"<div class='cc-row'>"
            f"<span class='status-badge {css}'>{item.get('state', '')}</span> "
            f"<strong>{item.get('document', '')}</strong> — {item.get('note', '')}"
            f"</div>",
            unsafe_allow_html=True,
        )

    if items:
        csv_bytes = generate_checklist_csv(items)
        st.download_button(
            "Download Document Checklist (CSV)",
            data=csv_bytes,
            file_name="claimclear_document_checklist.csv",
            mime="text/csv",
        )
