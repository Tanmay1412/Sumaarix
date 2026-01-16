import streamlit as st
from configs.settings import MAX_PDF_SIZE_MB

def upload_pdf():
    st.markdown("""
    <div style='margin-bottom: 0.5em;'>
        <span style='font-size:1.2em; color:#b721ff; font-weight:600;'>✨ Select your PDF file below:</span>
    </div>
    """, unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    if uploaded_file is not None:
        file_size_mb = uploaded_file.size / (1024 * 1024)
        if file_size_mb > MAX_PDF_SIZE_MB:
            st.warning(f"⚠️ Large file ({file_size_mb:.1f}MB) - Summarization may take longer")
    return uploaded_file