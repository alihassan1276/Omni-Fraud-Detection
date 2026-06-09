"""Model loading utilities — Google Gemini API client initialization."""

import os
import streamlit as st
from .architecture import GeminiAnalyzer


@st.cache_resource
def load_model():
    """Initialize the Gemini Analyzer with API key.

    Looks for the API key in this order:
    1. Streamlit secrets (st.secrets["GOOGLE_API_KEY"])
    2. Environment variable (GOOGLE_API_KEY)

    Returns:
        GeminiAnalyzer instance or None if API key is not found
    """
    api_key = None

    # Try Streamlit secrets first
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except (KeyError, FileNotFoundError, AttributeError):
        pass

    # Fall back to environment variable
    if not api_key:
        api_key = os.environ.get("GOOGLE_API_KEY")

    if not api_key:
        st.error(
            "⚠️ **Google AI Studio API Key Required**\n\n"
            "Please provide your API key via one of these methods:\n\n"
            "**Option 1:** Create `.streamlit/secrets.toml` with:\n"
            "```\nGOOGLE_API_KEY = \"your-key-here\"\n```\n\n"
            "**Option 2:** Set environment variable:\n"
            "```\nset GOOGLE_API_KEY=your-key-here\n```\n\n"
            "Get a free API key at [aistudio.google.com](https://aistudio.google.com/)"
        )
        return None

    try:
        analyzer = GeminiAnalyzer(api_key=api_key)
        return analyzer
    except Exception as e:
        st.error(f"❌ Failed to initialize Gemini client: {e}")
        return None
