import streamlit as st

def show_progress(progress_text, progress_value):
    st.markdown(f"<span style='color:#b721ff; font-weight:600; font-size:1.1em;'>{progress_text}</span>", unsafe_allow_html=True)
    progress_bar = st.progress(progress_value)