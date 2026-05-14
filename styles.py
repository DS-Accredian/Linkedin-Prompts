import streamlit as st

def apply_styles():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Outfit:wght@400;600;700&display=swap');

        :root {
            --linkedin-blue: #0077B5;
            --bg-light: #F3F6F8;
            --card-bg: #FFFFFF;
            --text-main: #1D2226;
            --premium-gold: #C37D16;
            --border-color: #DEE3E7;
        }

        .stApp {
            background-color: var(--bg-light) !important;
            color: var(--text-main) !important;
            font-family: 'Inter', sans-serif;
        }

        /* Visibility for all text */
        .stApp [data-testid="stMarkdownContainer"] p, 
        .stApp [data-testid="stMarkdownContainer"] h1,
        .stApp [data-testid="stMarkdownContainer"] h2,
        .stApp [data-testid="stMarkdownContainer"] h3,
        .stApp [data-testid="stMarkdownContainer"] li,
        .stApp label,
        .stApp .stText,
        .stApp span {
            color: var(--text-main) !important;
        }

        h1, h2, h3 {
            font-family: 'Outfit', sans-serif;
            color: var(--linkedin-blue) !important;
            font-weight: 700;
        }

        /* Sidebar Visibility */
        [data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            border-right: 1px solid var(--border-color);
        }
        
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
            color: var(--text-main) !important;
        }

        /* BUTTON FIX - FORCE WHITE TEXT */
        button[kind="secondary"], button[kind="primary"], .stButton > button {
            background-color: var(--linkedin-blue) !important;
            border-radius: 24px !important;
            border: none !important;
            padding: 0.6rem 2.5rem !important;
        }

        /* Override the global markdown color specifically for buttons */
        .stApp .stButton > button [data-testid="stMarkdownContainer"] p,
        .stApp .stButton > button [data-testid="stMarkdownContainer"],
        .stApp .stButton > button p,
        .stApp .stButton > button span,
        .stApp .stButton > button div,
        .stApp .stButton > button label,
        .stApp .stButton > button * {
            color: #FFFFFF !important;
            fill: #FFFFFF !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
        }

        .stButton>button:hover {
            background-color: #005E93 !important;
            box-shadow: 0 4px 12px rgba(0, 119, 181, 0.4);
        }

        /* Progress Bar */
        .stProgress > div > div > div > div {
            background-color: var(--linkedin-blue) !important;
        }

        /* Expert Tips */
        .expert-tip {
            background-color: #FFF9F2 !important;
            padding: 1.5rem;
            border-radius: 8px;
            border-left: 5px solid var(--premium-gold);
            margin: 1.5rem 0;
            color: #855B1B !important;
            font-size: 0.95rem;
        }
        
        .expert-tip-header {
            color: var(--premium-gold) !important;
            font-weight: 700;
            text-transform: uppercase;
            font-size: 0.8rem;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }

        code {
            color: var(--linkedin-blue) !important;
            background-color: rgba(0, 119, 181, 0.05) !important;
            border: 1px solid rgba(0, 119, 181, 0.1);
        }
        </style>
    """, unsafe_allow_html=True)
