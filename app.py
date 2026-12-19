import os
import streamlit as st
from config import APP_NAME, DISCLAIMER_TEXT, GEMINI_API_KEY, LOGO_PATH
from database import init_db
from pages import (
    about,
    appeal_generator,
    billing_review,
    claim_history,
    claim_review,
    dashboard,
    denial_analyzer,
    document_checker,
    policy_checker,
)

st.set_page_config(page_title=f"{APP_NAME} | Health Insurance Claim Assistant", page_icon="🛡️", layout="wide")
init_db()

# Initialize session state
st.session_state.setdefault("nav_page", "Dashboard")
st.session_state.setdefault("documents", {})
st.session_state.setdefault("analysis_results", {})
st.session_state.setdefault("claim_meta", {})
st.session_state.setdefault("demo_mode", not bool(GEMINI_API_KEY))

# Custom healthcare styling (white, dark blue, light blue, lavender)
st.markdown(
    """
    <style>
    .stApp { background-color: #FFFFFF; }
    [data-testid="stSidebar"] { background-color: #F3F0FF; border-right: 1px solid #E2E8F0; }
    .cc-title { color: #1E3A8A; font-weight: 700; margin-bottom: 0.25rem; }
    .cc-card {
        background: #FFFFFF; border: 1px solid #DBEAFE; border-left: 5px solid #1E40AF;
        border-radius: 10px; padding: 18px; margin-bottom: 12px;
        box-shadow: 0 2px 6px rgba(30, 58, 138, 0.06);
    }
    .cc-card-lavender { background: #F5F3FF; border-left-color: #7C3AED; }
    .cc-card-blue { background: #EFF6FF; border-left-color: #2563EB; }
    .cc-card-label { font-size: 0.9rem; color: #475569; font-weight: 600; }
    .cc-card-value { font-size: 2rem; color: #1E3A8A; font-weight: 700; margin-top: 4px; }
    .cc-row {
        padding: 10px 14px; border-radius: 8px; border: 1px solid #E2E8F0;
        margin-bottom: 8px; background: #FFFFFF;
    }
    .status-badge {
        display: inline-block; padding: 3px 10px; border-radius: 12px;
        font-size: 0.8rem; font-weight: 700; margin-right: 8px;
    }
    .status-green { background: #DCFCE7; color: #166534; }
    .status-yellow { background: #FEF9C3; color: #854D0E; }
    .status-red { background: #FEE2E2; color: #991B1B; }
    .cc-disclaimer {
        font-size: 0.78rem; color: #64748B; border-top: 1px solid #E2E8F0;
        padding-top: 10px; margin-top: 28px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar branding & navigation
with st.sidebar:
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, width=160)
    else:
        st.markdown(
            """
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
              <svg width="36" height="36" viewBox="0 0 24 24" fill="none">
                <path d="M12 2L4 5v6c0 5.55 3.84 10.74 8 12 4.16-1.26 8-6.45 8-12V5l-8-3z" fill="#1E40AF"/>
                <path d="M11 7h2v4h4v2h-4v4h-2v-4H7v-2h4V7z" fill="#FFFFFF"/>
              </svg>
              <span style="font-size:1.5rem;font-weight:800;color:#1E3A8A;">ClaimClear</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.session_state.demo_mode = st.toggle(
        "Demo Mode (Offline Sample Data)",
        value=st.session_state.demo_mode,
        help="Test all features using fictional patient data without an API key.",
    )
    if not GEMINI_API_KEY and not st.session_state.demo_mode:
        st.warning("No GEMINI_API_KEY found in .env. Turn on Demo Mode or add a key.")

    PAGES = {
        "Dashboard": dashboard.render,
        "New Claim Review": claim_review.render,
        "Policy Coverage": policy_checker.render,
        "Document Checker": document_checker.render,
        "Billing Review": billing_review.render,
        "Denial Analyzer": denial_analyzer.render,
        "Appeal Generator": appeal_generator.render,
        "Claim History": claim_history.render,
        "About Project": about.render,
    }
    page_names = list(PAGES.keys())
    selected = st.radio(
        "Navigation",
        page_names,
        index=page_names.index(st.session_state.nav_page),
        label_visibility="collapsed",
    )
    st.session_state.nav_page = selected

# Render active page
PAGES[st.session_state.nav_page]()

st.markdown(f"<div class='cc-disclaimer'>{DISCLAIMER_TEXT}</div>", unsafe_allow_html=True)
