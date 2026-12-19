import pandas as pd
import streamlit as st
from database import get_dashboard_stats


def render():
    st.markdown("<h1 class='cc-title'>Welcome to ClaimClear</h1>", unsafe_allow_html=True)
    st.caption("AI-powered health insurance claim pre-check, document verification, and appeal assistant.")

    stats = get_dashboard_stats()
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f"<div class='cc-card'><div class='cc-card-label'>Total Claims Reviewed</div>"
            f"<div class='cc-card-value'>{stats['total_claims']}</div></div>",
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"<div class='cc-card cc-card-lavender'><div class='cc-card-label'>Claims Needing Attention</div>"
            f"<div class='cc-card-value'>{stats['needs_attention']}</div></div>",
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"<div class='cc-card cc-card-blue'><div class='cc-card-label'>Documents Checked</div>"
            f"<div class='cc-card-value'>{stats['docs_checked']}</div></div>",
            unsafe_allow_html=True,
        )

    st.markdown("### Quick Actions")
    q1, q2, q3 = st.columns(3)
    if q1.button("Start New Claim Review", type="primary"):
        st.session_state.nav_page = "New Claim Review"
        st.rerun()
    if q2.button("Analyze Rejection Letter"):
        st.session_state.nav_page = "Denial Analyzer"
        st.rerun()
    if q3.button("Draft Appeal Letter"):
        st.session_state.nav_page = "Appeal Generator"
        st.rerun()

    st.markdown("### Recent Claim Activities")
    if stats["recent_claims"]:
        df = pd.DataFrame(
            [
                {
                    "Claim Ref": c["claim_ref"],
                    "Patient / ID": c["patient_alias"],
                    "Insurer": c["insurer_name"],
                    "Date": c["review_date"],
                    "Docs": c["docs_count"],
                    "Status": c["status"],
                }
                for c in stats["recent_claims"]
            ]
        )
        st.dataframe(df, hide_index=True)
    else:
        st.info("No claims reviewed yet. Start a **New Claim Review** or enable **Demo Mode** in the sidebar.")
