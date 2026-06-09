"""
Omni Fraud Detection System -- Powered by Google Gemini AI
Main Streamlit Application
"""

import streamlit as st
from PIL import Image

from model import load_model
from preprocessing import prepare_image_for_api, get_image_info
from ui import apply_custom_css, render_header, render_footer, render_sidebar


# ========================= PAGE CONFIG =========================
st.set_page_config(
    page_title="Omni Fraud Detection System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ========================= MAIN APPLICATION =========================


def main():
    """Main application entry point."""
    # Apply custom CSS
    apply_custom_css()

    # Render header
    render_header()

    # Load Gemini analyzer
    analyzer = load_model()

    if analyzer is None:
        return

    # Render sidebar and get settings
    show_debug = render_sidebar()

    # Two-column layout
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
        <div class="section-title">
            <span class="icon">&#128228;</span> Upload & Configuration
        </div>
        """,
            unsafe_allow_html=True,
        )

        # Fraud Mode Selector
        analysis_type = st.selectbox(
            "Select Analysis Mode",
            ["Document Forgery", "KYC / Identity Fraud", "Synthetic Media / Deepfake"],
            help="Choose the type of fraud analysis to perform on the uploaded image.",
        )

        uploaded_file = st.file_uploader(
            "Select an image file...",
            type=["jpg", "jpeg", "png"],
            help="Upload a JPG, JPEG, or PNG format image for fraud analysis",
        )

        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Input Image", width="stretch")

            if show_debug:
                info = get_image_info(image)
                st.markdown("**Image Metadata:**")
                st.write(f"- File Format: {info['format']}")
                st.write(f"- Color Mode: {info['mode']}")
                st.write(f"- Dimensions: {info['width']} x {info['height']}")

            st.markdown(
                """
            <div class="upload-tips">
                <p><strong>Tips for best results:</strong></p>
                <p>&#10003; High-resolution images recommended</p>
                <p>&#10003; Ensure document text is clearly legible</p>
                <p>&#10003; Minimal compression artifacts</p>
            </div>
            """,
                unsafe_allow_html=True,
            )

    with col2:
        st.markdown(
            """
        <div class="section-title">
            <span class="icon">&#128202;</span> Analysis Results
        </div>
        """,
            unsafe_allow_html=True,
        )

        if uploaded_file is not None:
            if st.button("Run Forensic Analysis", width="stretch"):
                with st.spinner("Analyzing image with Gemini AI..."):
                    # Prepare image bytes for the API
                    image_bytes, mime_type = prepare_image_for_api(image)

                    if image_bytes is None:
                        st.error("Could not process the uploaded image.")
                        return

                    if show_debug:
                        st.markdown("**API Request Diagnostics:**")
                        st.write(f"- Image size: {len(image_bytes):,} bytes")
                        st.write(f"- MIME type: {mime_type}")
                        st.write(f"- Mode: {analysis_type}")
                        st.write(f"- Model: {analyzer.model_name}")

                    # Analyze with Gemini
                    result = analyzer.analyze_image(
                        image_bytes, analysis_type=analysis_type, mime_type=mime_type
                    )

                    if show_debug:
                        st.markdown("**Raw API Response:**")
                        st.json(result)

                    # Extract results
                    verdict = result.get("verdict", "UNKNOWN")
                    confidence = float(result.get("confidence", 0))
                    fake_score = float(result.get("fake_score", 50))
                    real_score = float(result.get("real_score", 50))
                    reasoning = result.get("reasoning", "No analysis available.")
                    indicators = result.get("indicators", [])

                    # ---- VERDICT CARD ----
                    if verdict == "FRAUDULENT":
                        st.markdown(
                            """
                        <div class="verdict-card verdict-fake">
                            <div class="verdict-label" style="color: #fca5a5;">Detection Result</div>
                            <div class="verdict-title" style="color: #f87171;">FRAUDULENT</div>
                            <div class="verdict-desc" style="color: #fca5a5;">
                                This image exhibits strong forensic indicators of manipulation, forgery, or synthetic generation.
                            </div>
                        </div>
                        """,
                            unsafe_allow_html=True,
                        )
                    elif verdict == "AUTHENTIC":
                        st.markdown(
                            """
                        <div class="verdict-card verdict-real">
                            <div class="verdict-label" style="color: #6ee7b7;">Detection Result</div>
                            <div class="verdict-title" style="color: #34d399;">AUTHENTIC</div>
                            <div class="verdict-desc" style="color: #6ee7b7;">
                                This image exhibits characteristics consistent with genuine, untampered photographic content.
                            </div>
                        </div>
                        """,
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            """
                        <div class="verdict-card verdict-unknown">
                            <div class="verdict-label" style="color: #fde68a;">Detection Result</div>
                            <div class="verdict-title" style="color: #fbbf24;">INCONCLUSIVE</div>
                            <div class="verdict-desc" style="color: #fde68a;">
                                The analysis could not reach a definitive conclusion regarding the authenticity of the image.
                            </div>
                        </div>
                        """,
                            unsafe_allow_html=True,
                        )

                    # ---- CONFIDENCE BARS ----
                    st.markdown(
                        """
                    <div style="margin-top: 0.5rem; margin-bottom: 0.25rem;">
                        <div class="sg-title" style="font-size: 0.7rem; font-weight: 700;
                                    letter-spacing: 0.12em; text-transform: uppercase;
                                    color: #6a6a90; margin-bottom: 0.75rem;">
                            Confidence Scores
                        </div>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )

                    fake_width = min(fake_score, 100)
                    real_width = min(real_score, 100)

                    st.markdown(
                        f"""
                    <div class="score-bar-container score-bar-fake">
                        <div class="score-bar-label">
                            <span style="color: #fca5a5;">Fraudulent Indicators</span>
                            <span style="color: #f87171; font-weight: 700;">{fake_score:.1f}%</span>
                        </div>
                        <div class="score-bar-track">
                            <div class="score-bar-fill" style="width: {fake_width}%;"></div>
                        </div>
                    </div>

                    <div class="score-bar-container score-bar-real">
                        <div class="score-bar-label">
                            <span style="color: #6ee7b7;">Authentic Indicators</span>
                            <span style="color: #34d399; font-weight: 700;">{real_score:.1f}%</span>
                        </div>
                        <div class="score-bar-track">
                            <div class="score-bar-fill" style="width: {real_width}%;"></div>
                        </div>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )

                    # ---- REASONING ----
                    st.markdown(
                        f"""
                    <div class="reasoning-card">
                        <div class="reasoning-title">Forensic Analysis</div>
                        <div class="reasoning-body">{reasoning}</div>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )

                    # ---- FORENSIC INDICATORS as chips ----
                    if indicators:
                        chips_html = ""
                        for ind in indicators:
                            chips_html += f'<span class="forensic-chip">{ind}</span>'

                        st.markdown(
                            f"""
                        <div style="margin-top: 1rem;">
                            <div class="sg-title" style="font-size: 0.7rem; font-weight: 700;
                                        letter-spacing: 0.12em; text-transform: uppercase;
                                        color: #6a6a90; margin-bottom: 0.5rem;">
                                Detected Anomalies
                            </div>
                            <div class="forensic-tags">
                                {chips_html}
                            </div>
                        </div>
                        """,
                            unsafe_allow_html=True,
                        )

                    # ---- CONFIDENCE SUMMARY ----
                    if verdict == "FRAUDULENT":
                        cs_color = "#f87171"
                    elif verdict == "AUTHENTIC":
                        cs_color = "#34d399"
                    else:
                        cs_color = "#fbbf24"

                    st.markdown(
                        f"""
                    <div class="confidence-summary" style="margin-top: 1.25rem;">
                        <div class="cs-label">Classification Output</div>
                        <div class="cs-value" style="color: {cs_color};">{verdict} &mdash; {confidence:.1f}% confidence</div>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )
        else:
            st.markdown(
                """
            <div style="text-align: center; padding: 3rem 1rem;
                        color: #6a6a90; animation: fadeIn 0.6s ease-out;">
                <div style="font-size: 2.5rem; margin-bottom: 0.75rem; opacity: 0.5;">&#128269;</div>
                <p style="font-size: 0.95rem; color: #6a6a90 !important;">
                    Upload an image and select analysis mode to begin
                </p>
            </div>
            """,
                unsafe_allow_html=True,
            )

    # Render footer
    render_footer()


if __name__ == "__main__":
    main()
