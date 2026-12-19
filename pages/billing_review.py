import pandas as pd
import streamlit as st
from agents.orchestrator import ClaimClearOrchestrator


def render():
    st.markdown("<h1 class='cc-title'>Medical Billing & Coding Review</h1>", unsafe_allow_html=True)
    st.caption("Flags potential inconsistencies for human verification. Never invents codes or alters bills.")
    docs = st.session_state.get("documents", {})
    demo_mode = st.session_state.get("demo_mode", False)

    if st.button("Run Billing & Coding Review", type="primary"):
        if not docs:
            st.warning("Please upload documents in **New Claim Review** first.")
            return
        try:
            with st.spinner("Checking hospital bills and coding consistency..."):
                res = ClaimClearOrchestrator().run_billing_review(docs, demo_mode=demo_mode)
                st.session_state.analysis_results["billing"] = res
        except Exception as exc:
            st.error(str(exc))

    data = st.session_state.get("analysis_results", {}).get("billing")
    if not data:
        st.info("No billing review yet. Click **Run Billing & Coding Review**.")
        return

    st.info(f"**Overall Billing Risk Level:** {data.get('overall_risk', 'Unknown')}")

    flagged = data.get("flagged_items", [])
    if flagged:
        st.markdown("### Flagged Items for Human Verification")
        df = pd.DataFrame(flagged).rename(
            columns={
                "item": "Item",
                "source": "Source",
                "issue": "Potential Issue",
                "why_human_review": "Why Human Review Needed",
            }
        )
        st.dataframe(df, hide_index=True)

    missing = data.get("missing_info", [])
    if missing:
        st.markdown("### Missing Billing Information")
        for m in missing:
            st.warning(m)
