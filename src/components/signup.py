import streamlit as st
import re
from components.auth import register_user, user_exists

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def signup_page():
    st.markdown("""
    <style>
    @keyframes gradientShift {
      0% { background-position: 0% 50%; }
      50% { background-position: 100% 50%; }
      100% { background-position: 0% 50%; }
    }
    @keyframes pulse {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.05); }
    }
    @keyframes shimmer {
      0% { background-position: -1000px 0; }
      100% { background-position: 1000px 0; }
    }
    @keyframes slideIn {
      from { opacity: 0; transform: translateY(30px); }
      to { opacity: 1; transform: translateY(0); }
    }
    @keyframes glow {
      0%, 100% { box-shadow: 0 0 20px rgba(255,212,82,0.4), 0 0 40px rgba(33,212,253,0.2); }
      50% { box-shadow: 0 0 30px rgba(255,212,82,0.6), 0 0 60px rgba(33,212,253,0.4); }
    }
    .page-background {
      background: linear-gradient(-45deg, #b721ff, #ff9068, #ffd452, #21d4fd);
      background-size: 400% 400%;
      animation: gradientShift 15s ease infinite;
      min-height: 100vh;
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      z-index: -1;
    }
    .rainbow-title {
      background: linear-gradient(90deg, #21d4fd, #b721ff, #ff9068, #ffd452, #21d4fd);
      background-size: 200% auto;
      animation: gradientShift 4s linear infinite;
      -webkit-background-clip: text;
      color: transparent;
      font-size: 3em;
      font-weight: 900;
      text-align: center;
      margin-bottom: 0.5em;
    }
    .signup-container {
      background: rgba(255, 255, 255, 0.15) !important;
      backdrop-filter: blur(20px) !important;
      padding: 45px !important;
      border-radius: 24px !important;
      border: 2px solid rgba(255, 255, 255, 0.25) !important;
      box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37) !important;
      animation: slideIn 0.8s ease-out, glow 3s ease-in-out infinite !important;
      margin: 50px auto !important;
    }
    .stTextInput>div>div>input {
      background: rgba(255, 255, 255, 0.9) !important;
      border: 2px solid #21d4fd !important;
      border-radius: 12px !important;
      color: #000000 !important;
      font-weight: 600 !important;
      font-size: 16px !important;
      transition: all 0.3s ease !important;
    }
    .stTextInput>div>div>input::placeholder {
      color: #666666 !important;
    }
    .stTextInput>div>div>input:focus {
      border-color: #ff9068 !important;
      box-shadow: 0 0 20px rgba(255,144,104,0.3) !important;
    }
    </style>
    <div class="page-background"></div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="rainbow-title">📝 Join Summarix</div>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.3em; color: white; font-weight: 600; text-shadow: 0 2px 4px rgba(0,0,0,0.3);">Create Your Account Today</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        username = st.text_input("👤 Username", placeholder="Choose a username")
        email = st.text_input("📧 Email", placeholder="Enter your email")
        password = st.text_input("🔑 Password", type="password", placeholder="Create a strong password")
        confirm_password = st.text_input("🔐 Confirm Password", type="password", placeholder="Confirm your password")
        
        col_btn1, col_btn2 = st.columns(2, gap="small")
        with col_btn1:
            if st.button("✨ Create Account", use_container_width=True, type="primary"):
                if not username or not email or not password or not confirm_password:
                    st.warning("Please fill in all fields")
                elif len(username) < 3:
                    st.error("Username must be at least 3 characters")
                elif user_exists(username):
                    st.error("Username already exists. Choose another one.")
                elif not is_valid_email(email):
                    st.error("Please enter a valid email address")
                elif len(password) < 6:
                    st.error("Password must be at least 6 characters")
                elif password != confirm_password:
                    st.error("Passwords do not match")
                else:
                    success, message = register_user(username, email, password)
                    if success:
                        st.success(message)
                        st.session_state.page = "login"
                        st.rerun()
                    else:
                        st.error(message)
        
        with col_btn2:
            if st.button("🔙 Back to Login", use_container_width=True):
                st.session_state.page = "login"
                st.rerun()
