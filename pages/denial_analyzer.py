import streamlit as st
from agents.orchestrator import ClaimClearOrchestrator


def render():
    st.markdown("<h1 class='cc-title'>Claim Rejection & Denial Analyzer</h1>", unsafe_allow_html=True)
    docs = st.session_state.get("documents", {})
    demo_mode = st.session_state.get("demo_mode", False)

    if st.button("Analyze Rejection Letter", type="primary"):
        if "Insurance Rejection Letter" not in docs and not demo_mode:
            st.warning("Please upload an **Insurance Rejection Letter** in **New Claim Review** first.")
            return
        try:
            with st.spinner("Analyzing rejection letter..."):
                res = ClaimClearOrchestrator().run_denial_analysis(docs, demo_mode=demo_mode)
                st.session_state.analysis_results["denial"] = res
        except Exception as exc:
            st.error(str(exc))

    data = st.session_state.get("analysis_results", {}).get("denial")
    if not data:
        st.info("Upload a rejection letter (or enable Demo Mode) and click **Analyze Rejection Letter**.")
        return

    st.markdown("### Plain-English Explanation")
    st.success(data.get("plain_english", ""))

    st.markdown("### Stated Rejection Reasons")
    for r in data.get("stated_reasons", []):
        st.markdown(f"- {r}")

    st.markdown("### Relevant Policy Clauses")
    for c in data.get("relevant_clauses", []):
        st.markdown(f"- {c}")

    st.markdown("### Supporting Documents Needed")
    for d in data.get("supporting_docs_needed", []):
        st.markdown(f"- {d}")

    st.markdown("### Suggested Next Steps")
    for idx, step in enumerate(data.get("next_steps", []), start=1):
        st.markdown(f"{idx}. {step}")
