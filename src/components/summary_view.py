import streamlit as st

def display_summary(summary):
    st.markdown("""
    <style>
    @keyframes slideInLeft {
      from { opacity: 0; transform: translateX(-50px); }
      to { opacity: 1; transform: translateX(0); }
    }
    @keyframes shimmer {
      0% { background-position: -1000px 0; }
      100% { background-position: 1000px 0; }
    }
    @keyframes borderGlow {
      0%, 100% { border-color: rgba(33,212,253,0.3); }
      50% { border-color: rgba(183,33,255,0.5); }
    }
    @keyframes spin {
      0% { transform: rotate(0deg); }
      100% { transform: rotate(360deg); }
    }
    @keyframes titleGlow {
      0%, 100% { text-shadow: 0 0 10px rgba(255, 144, 104, 0.6), 0 0 20px rgba(33, 212, 253, 0.4); }
      50% { text-shadow: 0 0 20px rgba(183, 33, 255, 0.8), 0 0 30px rgba(255, 212, 82, 0.6); }
    }
    .summary-box {
      background: #f0f8ff !important;
      padding: 32px !important;
      border-radius: 18px !important;
      border: 3px solid transparent;
      background-clip: padding-box;
      box-shadow: 0 10px 40px rgba(33,212,253,0.15), inset 0 1px 0 rgba(255,255,255,0.6);
      animation: slideInLeft 0.8s ease-out !important;
      position: relative;
      overflow: hidden;
    }
    .summary-box::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 4px;
      background: linear-gradient(90deg, #ff9068, #21d4fd, #b721ff, #ffd452, #ff9068);
      background-size: 200% auto;
      animation: shimmer 3s linear infinite;
    }
    </style>
    <h2 style='
        background: linear-gradient(135deg, #ff9068, #21d4fd, #b721ff, #ffd452) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        font-size: 2.8em !important;
        font-weight: 900 !important;
        animation: titleGlow 3s ease-in-out infinite !important;
        letter-spacing: 1px !important;
        text-shadow: none !important;
    '>📋 Your AI Summary</h2>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="
        color: #000000 !important;
        font-size: 18px !important;
        line-height: 1.9 !important;
        font-family: 'Segoe UI', Arial, sans-serif !important;
        margin: 20px 0 !important;
        letter-spacing: 0.5px;
        display: block !important;
        text-decoration: none !important;
    ">
        {summary}
    </p>
    """, unsafe_allow_html=True)
    
    # Download button with attractive styling
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.download_button(
            label="⬇️ Download Summary as Text",
            data=summary,
            file_name="summary.txt",
            mime="text/plain",
            key="download_summary",
            use_container_width=True
        )