import streamlit as st
from components.auth import verify_user

def login_page():
    st.markdown("""
    <style>
    @keyframes gradientShift {
      0% { background-position: 0% 50%; }
      50% { background-position: 100% 50%; }
      100% { background-position: 0% 50%; }
    }
    @keyframes floatUp {
      0% { transform: translateY(0px) scale(1); opacity: 1; }
      100% { transform: translateY(-100px) scale(0); opacity: 0; }
    }
    @keyframes glow {
      0%, 100% { box-shadow: 0 0 20px rgba(33,212,253,0.4), 0 0 40px rgba(183,33,255,0.2); }
      50% { box-shadow: 0 0 30px rgba(33,212,253,0.6), 0 0 60px rgba(183,33,255,0.4); }
    }
    @keyframes slideIn {
      from { opacity: 0; transform: translateY(30px); }
      to { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeInScale {
      from { opacity: 0; transform: scale(0.95); }
      to { opacity: 1; transform: scale(1); }
    }
    @keyframes thumbsUp {
      0% { transform: scale(0); }
      50% { transform: scale(1.2); }
      100% { transform: scale(1); }
    }
    .page-background {
      background: linear-gradient(-45deg, #ff9068, #21d4fd, #b721ff, #ffd452);
      background-size: 400% 400%;
      animation: gradientShift 15s ease infinite;
      min-height: 100vh;
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      z-index: -1;
    }
    .floating-particle {
      position: fixed;
      pointer-events: none;
      font-size: 2em;
    }
    .rainbow-title {
      background: linear-gradient(90deg, #ff9068, #ffd452, #21d4fd, #b721ff, #ff9068);
      background-size: 200% auto;
      animation: gradientShift 4s linear infinite;
      -webkit-background-clip: text;
      color: transparent;
      font-size: 3em;
      font-weight: 900;
      text-align: center;
      margin-bottom: 0.5em;
      text-shadow: 0 0 30px rgba(255,144,104,0.3);
    }
    .login-container {
      background: rgba(44, 62, 80, 0.1) !important;
      backdrop-filter: blur(10px) !important;
      padding: 0px !important;
      border-radius: 0px !important;
      border: none !important;
      box-shadow: none !important;
      animation: none !important;
      margin: 0px !important;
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
      border-color: #b721ff !important;
      box-shadow: 0 0 20px rgba(183, 33, 255, 0.3) !important;
    }
    .stButton>button {
      animation: fadeInScale 0.6s ease-out !important;
      transition: all 0.3s ease !important;
    }
    .stButton>button:hover {
      transform: translateY(-2px) !important;
      box-shadow: 0 8px 20px rgba(0,0,0,0.2) !important;
    }
    </style>
    <div class="page-background"></div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="rainbow-title">🔐 Summarix Login</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<label style="color: #000000; font-weight: 700; font-size: 1.1em;">👤 Username</label>', unsafe_allow_html=True)
        username = st.text_input("👤 Username", placeholder="Enter your username", label_visibility="collapsed")
        st.markdown('<label style="color: #000000; font-weight: 700; font-size: 1.1em;">🔑 Password</label>', unsafe_allow_html=True)
        password = st.text_input("🔑 Password", type="password", placeholder="Enter your password", label_visibility="collapsed")
        
        col_btn1, col_btn2 = st.columns(2, gap="small")
        with col_btn1:
            if st.button("🚀 Login", use_container_width=True, type="primary"):
                if username and password:
                    success, message = verify_user(username, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.warning("Please enter both username and password")
        
        with col_btn2:
            if st.button("✨ Sign Up", use_container_width=True):
                st.session_state.page = "signup"
                st.rerun()
