
import streamlit as st


def load_styles():
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #090e1c 0%, #10182b 55%, #11152b 100%);
        color: #f8fafc;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    section[data-testid="stSidebar"] {
        background: #080d19;
        border-right: 1px solid #25314a;
    }

    section[data-testid="stSidebar"] * {
        color: #e2e8f0;
    }

    h1, h2, h3 {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    p, label {
        color: #cbd5e1;
    }

    .stTextInput input,
    .stNumberInput input,
    .stSelectbox div[data-baseweb="select"] {
        background-color: #18243a !important;
        color: #ffffff !important;
        border: 1px solid #34445f !important;
        border-radius: 10px !important;
    }

    .stTextInput input:focus,
    .stNumberInput input:focus {
        border: 1px solid #8b5cf6 !important;
        box-shadow: 0 0 0 1px #8b5cf6 !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, #6366f1, #9333ea);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 1.2rem;
        font-weight: 700;
        transition: 0.2s;
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #4f46e5, #7e22ce);
        transform: translateY(-2px);
        border: none;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(145deg, #17233a, #111b2e);
        border: 1px solid #2c3b57;
        border-radius: 15px;
        padding: 14px;
    }

    div[data-testid="stMetric"] {
        background: #17233a;
        border: 1px solid #2c3b57;
        padding: 18px;
        border-radius: 13px;
    }

    div[data-testid="stMetricValue"] {
        color: #c4b5fd;
    }

    hr {
        border-color: #293752 !important;
    }

    .stCaption {
        color: #94a3b8 !important;
    }

    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

    .stProgress > div > div > div {
        background: linear-gradient(90deg, #6366f1, #a855f7);
    }

    footer {
        visibility: hidden;
    }
    </style>
    """, unsafe_allow_html=True)
