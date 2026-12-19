import streamlit as st
from agents.orchestrator import ClaimClearOrchestrator


def render():
    st.markdown("<h1 class='cc-title'>Insurance Policy Coverage Checker</h1>", unsafe_allow_html=True)
    docs = st.session_state.get("documents", {})
    demo_mode = st.session_state.get("demo_mode", False)

    if st.button("Run Policy Coverage Analysis", type="primary"):
        if not docs:
            st.warning("Please upload documents in **New Claim Review** first.")
            return
        try:
            with st.spinner("Analyzing policy clauses, waiting periods, and exclusions..."):
                res = ClaimClearOrchestrator().run_policy_check(docs, demo_mode=demo_mode)
                st.session_state.analysis_results["policy"] = res
        except Exception as exc:
            st.error(str(exc))

    data = st.session_state.get("analysis_results", {}).get("policy")
    if not data:
        st.info("No policy analysis yet. Upload a policy and click **Run Policy Coverage Analysis**.")
        return

    st.info(f"**Overall Assessment:** {data.get('overall_status', 'Unknown')}")

    st.markdown("### Verified Facts (From Uploaded Policy)")
    for fact in data.get("verified_facts", []):
        st.markdown(f"- {fact}")

    st.markdown("### Exclusions, Limits & Sub-limits")
    for item in data.get("exclusions_and_limits", []):
        st.markdown(f"- {item}")

    st.markdown("### Waiting Period Check")
    st.write(data.get("waiting_period_check", ""))

    st.markdown("### Missing or Unclear Information")
    for item in data.get("missing_or_unclear", []):
        st.warning(item)

    st.markdown("### AI Suggestions (For Human Review)")
    for s in data.get("ai_suggestions", []):
        st.markdown(f"- {s}")
