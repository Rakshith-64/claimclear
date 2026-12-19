import streamlit as st
from database import delete_claim, get_all_claims


def render():
    st.markdown("<h1 class='cc-title'>Claim History</h1>", unsafe_allow_html=True)
    st.caption("Only summaries and metadata are stored locally. Delete any record permanently at any time.")

    claims = get_all_claims()
    if not claims:
        st.info("No saved claim records found.")
        return

    for c in claims:
        with st.expander(f"{c['claim_ref']} | {c['patient_alias']} | {c['status']} ({c['review_date']})"):
            st.write(f"**Insurer:** {c['insurer_name']}  \n**Hospital:** {c['hospital_name']}  \n**Docs Checked:** {c['docs_count']}")
            col1, col2 = st.columns(2)
            if col1.button("Load Summary into Workspace", key=f"load_{c['claim_ref']}"):
                st.session_state.analysis_results = c.get("summary", {})
                st.session_state.claim_meta = {
                    "claim_ref": c["claim_ref"],
                    "patient_alias": c["patient_alias"],
                    "insurer_name": c["insurer_name"],
                    "hospital_name": c["hospital_name"],
                }
                st.success(f"Loaded {c['claim_ref']} summary. Open any analysis tab to inspect.")
            if col2.button("Delete Record", key=f"del_{c['claim_ref']}"):
                delete_claim(c["claim_ref"])
                st.warning(f"Deleted record {c['claim_ref']}.")
                st.rerun()
