"""Custom CSS styles for the Streamlit application."""

import streamlit as st


def apply_custom_css():
    """Apply ultra-premium Aurora Dark Mode glassmorphism CSS styling."""
    st.markdown("""
    <style>
    /* ============================================================
       GOOGLE FONTS
       ============================================================ */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    /* ============================================================
       CSS VARIABLES
       ============================================================ */
    :root {
        --bg-color: #030305;
        --glass-bg: rgba(255, 255, 255, 0.02);
        --glass-border: rgba(255, 255, 255, 0.06);
        --glass-hover: rgba(255, 255, 255, 0.04);
        --text-primary: #ffffff;
        --text-secondary: #94a3b8;
        --text-muted: #475569;
        
        /* Aurora Palette */
        --aurora-1: #00f2fe;
        --aurora-2: #4facfe;
        --aurora-3: #f093fb;
        --aurora-4: #f5576c;
        
        --gradient-primary: linear-gradient(135deg, var(--aurora-1) 0%, var(--aurora-2) 100%);
        --gradient-secondary: linear-gradient(135deg, var(--aurora-3) 0%, var(--aurora-4) 100%);
        
        --radius-xl: 24px;
        --radius-lg: 16px;
        --radius-md: 12px;
        --radius-sm: 8px;
    }

    /* ============================================================
       GLOBAL RESET & BASE
       ============================================================ */
    .stApp, .stApp p, .stApp span, .stApp div, .stApp label, .stApp li {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Preserve Streamlit Material Icons */
    [data-testid="stIconMaterial"] {
        font-family: 'Material Symbols Rounded', 'Material Icons' !important;
    }

    .stApp {
        background-color: var(--bg-color) !important;
        background-image: 
            radial-gradient(circle at 15% 50%, rgba(0, 242, 254, 0.08), transparent 25%),
            radial-gradient(circle at 85% 30%, rgba(240, 147, 251, 0.08), transparent 25%),
            radial-gradient(circle at 50% 80%, rgba(79, 172, 254, 0.06), transparent 30%) !important;
    }

    .main {
        background: transparent !important;
        padding: 2rem 1rem;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem !important;
    }

    /* ============================================================
       TYPOGRAPHY
       ============================================================ */
    h1, h2, h3, h4, h5, h6, p, label, li {
        color: var(--text-primary);
    }

    .stMarkdown p, .stMarkdown li {
        color: var(--text-primary);
    }

    h1, h2, h3 {
        font-weight: 800;
        letter-spacing: -0.04em;
    }

    a {
        color: var(--aurora-1) !important;
        text-decoration: none;
        transition: all 0.3s ease;
    }

    a:hover {
        color: var(--aurora-3) !important;
        text-shadow: 0 0 10px rgba(240, 147, 251, 0.5);
    }

    /* ============================================================
       HEADER STYLES
       ============================================================ */
    .premium-header {
        text-align: center;
        padding: 3rem 1rem 2rem 1rem;
        animation: fadeInDown 1s cubic-bezier(0.16, 1, 0.3, 1);
        position: relative;
    }

    .premium-header h1 {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(to right, var(--aurora-1), var(--aurora-3), var(--aurora-1));
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientShift 5s linear infinite;
        margin-bottom: 0.5rem;
    }

    .premium-tagline {
        color: var(--text-secondary) !important;
        font-size: 1.1rem;
        font-weight: 500;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }

    /* ============================================================
       GLASSMORPHISM COMPONENTS
       ============================================================ */
    .glass-card, [data-testid="stSidebar"] > div:first-child, .stImage, [data-testid="stFileUploader"], .confidence-summary, .verdict-card {
        background: var(--glass-bg) !important;
        backdrop-filter: blur(24px) !important;
        -webkit-backdrop-filter: blur(24px) !important;
        border: 1px solid var(--glass-border) !important;
        border-radius: var(--radius-xl) !important;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5) !important;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }

    /* Hover effects for interactive glass elements */
    [data-testid="stFileUploader"]:hover {
        background: var(--glass-hover) !important;
        border-color: rgba(0, 242, 254, 0.3) !important;
        box-shadow: 0 0 40px rgba(0, 242, 254, 0.1) !important;
        transform: translateY(-2px);
    }

    /* ============================================================
       BUTTONS — Animated Neon
       ============================================================ */
    .stButton > button {
        background: var(--gradient-primary) !important;
        background-size: 200% auto !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 100px !important; /* Pill shape */
        padding: 1rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.05em !important;
        width: 100% !important;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
        box-shadow: 0 10px 20px -10px rgba(0, 242, 254, 0.5) !important;
        text-transform: uppercase;
    }

    .stButton > button:hover {
        background-position: right center !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 15px 30px -10px rgba(0, 242, 254, 0.7), 0 0 20px rgba(79, 172, 254, 0.4) !important;
    }

    .stButton > button span {
        color: #ffffff !important;
    }

    /* ============================================================
       FILE UPLOADER INTERNALS
       ============================================================ */
    [data-testid="stFileUploader"] {
        padding: 2.5rem !important;
        text-align: center;
    }

    /* ============================================================
       SIDEBAR & CHECKBOXES
       ============================================================ */
    [data-testid="stSidebar"] {
        background: transparent !important;
        border-right: none !important;
    }

    [data-testid="stSidebar"] > div:first-child {
        margin: 1rem;
        border-radius: var(--radius-xl);
        padding: 2rem 1.5rem !important;
    }

    .stCheckbox label {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
    }

    .stCheckbox div[data-testid="stCheckbox"] > div {
        border-color: var(--glass-border) !important;
        background: rgba(0,0,0,0.2) !important;
    }

    /* ============================================================
       PROGRESS BARS
       ============================================================ */
    .stProgress > div > div > div {
        background: var(--gradient-primary) !important;
        border-radius: 100px !important;
    }

    .stProgress > div > div {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 100px !important;
        height: 8px !important;
    }

    /* ============================================================
       ALERT BOXES
       ============================================================ */
    .stSuccess, .stError, .stInfo, .stWarning {
        background: rgba(0, 0, 0, 0.4) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: var(--radius-lg) !important;
    }

    /* ============================================================
       VERDICT RESULT CARDS (Custom UI)
       ============================================================ */
    .verdict-card {
        padding: 2.5rem 2rem;
        text-align: center;
        animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1);
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }

    .verdict-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; height: 4px;
        background: var(--gradient-primary);
    }

    .verdict-fake::before { background: linear-gradient(90deg, #ff0844, #ffb199); }
    .verdict-real::before { background: linear-gradient(90deg, #0ba360, #3cba92); }

    .verdict-label {
        font-size: 0.85rem;
        font-weight: 700;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        color: var(--text-secondary) !important;
        margin-bottom: 0.5rem;
    }

    .verdict-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 1rem;
        letter-spacing: -0.02em;
    }

    .verdict-fake .verdict-title { color: #ffb199 !important; text-shadow: 0 0 20px rgba(255, 8, 68, 0.3); }
    .verdict-real .verdict-title { color: #3cba92 !important; text-shadow: 0 0 20px rgba(11, 163, 96, 0.3); }

    .verdict-desc {
        font-size: 1rem;
        font-weight: 400;
        color: var(--text-secondary) !important;
        line-height: 1.6;
    }

    /* ============================================================
       SCORE BARS (Custom UI)
       ============================================================ */
    .score-bar-container { margin-bottom: 1.5rem; }
    
    .score-bar-label {
        display: flex;
        justify-content: space-between;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
        font-weight: 600;
        color: var(--text-secondary) !important;
    }

    .score-bar-track {
        width: 100%;
        height: 8px;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 100px;
        overflow: hidden;
    }

    .score-bar-fill {
        height: 100%;
        border-radius: 100px;
        transition: width 1s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .score-bar-fake .score-bar-fill {
        background: linear-gradient(90deg, #ff0844, #ffb199);
        box-shadow: 0 0 10px rgba(255, 8, 68, 0.5);
    }

    .score-bar-real .score-bar-fill {
        background: linear-gradient(90deg, #0ba360, #3cba92);
        box-shadow: 0 0 10px rgba(11, 163, 96, 0.5);
    }

    /* ============================================================
       REASONING & FORENSIC TAGS
       ============================================================ */
    .reasoning-card {
        background: rgba(0, 242, 254, 0.05);
        border: 1px solid rgba(0, 242, 254, 0.15);
        border-radius: var(--radius-lg);
        padding: 1.5rem;
        margin: 1.5rem 0;
        position: relative;
    }

    .reasoning-card::before {
        content: '"';
        position: absolute;
        top: -10px; left: 15px;
        font-size: 4rem;
        color: rgba(0, 242, 254, 0.1);
        font-family: serif;
    }

    .reasoning-card .reasoning-body {
        font-size: 1rem;
        line-height: 1.7;
        color: #e2e8f0 !important;
    }

    .forensic-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
        margin-top: 1rem;
    }

    .forensic-chip {
        padding: 0.5rem 1rem;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 100px;
        font-size: 0.85rem;
        font-weight: 500;
        color: var(--text-primary) !important;
        transition: all 0.3s ease;
    }

    .forensic-chip:hover {
        background: rgba(240, 147, 251, 0.1);
        border-color: rgba(240, 147, 251, 0.3);
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(240, 147, 251, 0.2);
    }

    /* ============================================================
       ANIMATIONS
       ============================================================ */
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-20px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Hide Streamlit elements */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    </style>
    """, unsafe_allow_html=True)
