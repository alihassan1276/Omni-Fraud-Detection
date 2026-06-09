"""Reusable UI components."""

import streamlit as st


def render_header():
    """Render the premium application header."""
    st.markdown("""
    <div class="premium-header">
        <h1>Omni Fraud Detection</h1>
        <p class="premium-tagline">
            Powered by Google Gemini AI
        </p>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render sleek, high-end sidebar.

    Returns:
        show_debug: Whether debug mode is enabled
    """
    with st.sidebar:
        st.markdown("""
        <div style='padding-bottom: 1.5rem; text-align: center;'>
            <div style='font-size: 1.5rem; font-weight: 800; letter-spacing: 0.1em;
                        background: linear-gradient(135deg, #00f2fe, #4facfe);
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
                SYSTEM SETTINGS
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05); border-radius: 16px; padding: 1.25rem; margin-bottom: 1rem;">
            <div style="font-size: 0.75rem; color: #94a3b8; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 0.25rem;">Intelligence Core</div>
            <div style="font-size: 1.1rem; font-weight: 600; color: #fff;">Gemini 3.5 Flash</div>
            <div style="margin-top: 0.5rem;">
                <span style="display: inline-block; padding: 0.2rem 0.6rem; background: rgba(0, 242, 254, 0.1); border: 1px solid rgba(0, 242, 254, 0.3); border-radius: 100px; font-size: 0.7rem; font-weight: 600; color: #00f2fe;">ONLINE</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05); border-radius: 16px; padding: 1.25rem; margin-bottom: 1rem;">
            <div style="font-size: 0.75rem; color: #94a3b8; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 0.25rem;">Active Modules</div>
            <div style="font-size: 0.85rem; color: #e2e8f0; line-height: 1.8;">
                ✓ Document Forgery<br>
                ✓ Identity Verification<br>
                ✓ Synthetic Media
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

        show_debug = st.checkbox("Enable Developer Diagnostics", value=False)

        if show_debug:
            st.markdown("""
            <div style='font-size: 0.8rem; color: #94a3b8; line-height: 1.5; padding-top: 0.5rem;'>
                Displays raw JSON API output and diagnostic metadata for forensic analysis.
            </div>
            """, unsafe_allow_html=True)

    return show_debug


def render_footer():
    """Render a minimal footer."""
    st.markdown("""
    <div style="text-align: center; margin-top: 4rem; padding: 2rem 0; border-top: 1px solid rgba(255,255,255,0.05);">
        <p style="font-size: 0.85rem; color: #64748b; letter-spacing: 0.05em;">
            INTELLIGENCE BY <a href="https://aistudio.google.com/" target="_blank" style="color: #00f2fe; text-decoration: none;">GOOGLE AI</a> 
            &nbsp;&middot;&nbsp; 
            INTERFACE BY <a href="https://streamlit.io/" target="_blank" style="color: #00f2fe; text-decoration: none;">STREAMLIT</a>
        </p>
    </div>
    """, unsafe_allow_html=True)
