import streamlit as st

def apply_styles():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Outfit:wght@400;600;700&display=swap');

        :root {
            --linkedin-blue: #0077B5;
            --bg-color: #F3F6F8;
            --text-main: #1D2226;
            --card-bg: #FFFFFF;
            --sidebar-bg: #FFFFFF;
            --premium-gold: #C37D16;
            --border-color: #DEE3E7;
        }

        @media (prefers-color-scheme: dark) {
            :root {
                --bg-color: #000000;
                --text-main: #E1E9EE;
                --card-bg: #1D2226;
                --sidebar-bg: #1D2226;
                --border-color: #444b52;
            }
        }

        .stApp {
            background-color: var(--bg-color);
            color: var(--text-main);
            font-family: 'Inter', sans-serif;
        }

        /* Primary Headings */
        h1, h2, h3 {
            font-family: 'Outfit', sans-serif;
            color: var(--linkedin-blue) !important;
            font-weight: 700;
        }

        /* Generic Text Visibility */
        .stApp p, .stApp label, .stApp span, .stApp li {
            color: var(--text-main);
        }

        /* Sidebar Visibility */
        [data-testid="stSidebar"] {
            background-color: var(--sidebar-bg) !important;
            border-right: 1px solid var(--border-color);
        }

        /* BUTTON FIX - FORCE WHITE TEXT */
        button[kind="secondary"], button[kind="primary"], .stButton > button {
            background-color: var(--linkedin-blue) !important;
            border-radius: 24px !important;
            border: none !important;
            padding: 0.6rem 2.5rem !important;
            color: #FFFFFF !important;
        }

        .stButton > button p, .stButton > button span {
            color: #FFFFFF !important;
            font-weight: 700 !important;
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
            background-color: var(--card-bg) !important;
            padding: 1.5rem;
            border-radius: 8px;
            border-left: 5px solid var(--premium-gold);
            margin: 1.5rem 0;
            color: var(--text-main) !important;
            border: 1px solid var(--border-color);
        }
        
        .expert-tip-header {
            color: var(--premium-gold) !important;
            font-weight: 700;
            text-transform: uppercase;
            font-size: 0.8rem;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }

        /* Fix for segmented control and pills text visibility */
        div[data-testid="stPills"] button, 
        div[data-testid="stSegmentedControl"] button {
            color: var(--text-main) !important;
        }

        /* Active state for chips */
        div[data-testid="stPills"] button[aria-selected="true"], 
        div[data-testid="stSegmentedControl"] button[aria-selected="true"] {
            background-color: var(--linkedin-blue) !important;
            color: #FFFFFF !important;
        }

        code {
            color: var(--linkedin-blue) !important;
            background-color: rgba(0, 119, 181, 0.05) !important;
            border: 1px solid rgba(0, 119, 181, 0.1);
        }
        </style>
        </style>
    """, unsafe_allow_html=True)
