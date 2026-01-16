import streamlit as st
from components.uploader import upload_pdf
from components.progress import show_progress
from components.summary_view import display_summary
from components.login import login_page
from components.signup import signup_page
from core.pdf_parser import extract_text_from_pdf
from core.chunker import chunk_text
from core.summarizer import summarize_text


# --- Vibrant Animated UI Enhancements ---
st.set_page_config(page_title="Summarix - PDF Summarizer", page_icon="🦄", layout="wide")

# Advanced animated styles
st.markdown("""
<style>
@keyframes rainbow {
  0%{color:#ff4b1f;} 20%{color:#ff9068;} 40%{color:#ffd452;} 60%{color:#21d4fd;} 80%{color:#b721ff;} 100%{color:#ff4b1f;}
}
@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.02); }
}
@keyframes glow {
  0%, 100% { text-shadow: 0 0 10px rgba(255,144,104,0.5), 0 0 20px rgba(33,212,253,0.3); }
  50% { text-shadow: 0 0 20px rgba(255,144,104,0.8), 0 0 40px rgba(183,33,255,0.5); }
}
.rainbow-text {
  font-size: 3em;
  font-weight: bold;
  animation: rainbow 4s linear infinite;
  text-align: center;
  margin-bottom: 0.2em;
}
.main {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}
.stButton>button {
    background: linear-gradient(90deg, #ff9068 0%, #fd746c 100%);
    color: white;
    border-radius: 12px;
    font-weight: bold;
    font-size: 1.1em;
    box-shadow: 0 4px 15px rgba(255,144,104,0.3);
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #21d4fd 0%, #b721ff 100%);
    color: #fff;
    box-shadow: 0 6px 25px rgba(33,212,253,0.4);
    transform: translateY(-2px);
}
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #ff9068 0%, #21d4fd 50%, #b721ff 100%) !important;
}
.stTextInput>div>div>input {
    background: #fffbe7 !important;
    border-radius: 8px !important;
    border: 2px solid #ffd452 !important;
}
.stAlert {
    border-radius: 12px !important;
    border-left: 5px solid !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="rainbow-text">✨ Summarix 🦄</div>', unsafe_allow_html=True)

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None
if "page" not in st.session_state:
    st.session_state.page = "login"
if "summary" not in st.session_state:
    st.session_state.summary = None
if "show_summary_page" not in st.session_state:
    st.session_state.show_summary_page = False

# Custom CSS for attractive UI
st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
    }
    .stProgress > div > div > div > div {
        background-color: #4CAF50;
    }
</style>
""", unsafe_allow_html=True)


# --- Animated Auth & Main App Flow ---
if not st.session_state.logged_in:
    if st.session_state.page == "signup":
        signup_page()
    else:
        login_page()
else:
    # Main App - Professional UI
    
    # Summary Page View
    if st.session_state.show_summary_page and st.session_state.summary:
        col1, col2, col3 = st.columns([1, 5, 1])
        with col1:
            st.write("")
        with col2:
            st.markdown(f"<h2 style='color:#21d4fd;'>Welcome, <span style='color:#ff9068'>{st.session_state.username}</span>! 👋</h2>", unsafe_allow_html=True)
        with col3:
            if st.button("← Back", type="secondary"):
                st.session_state.show_summary_page = False
                st.session_state.summary = None
                st.rerun()
        
        st.markdown("<hr style='border:2px solid #ffd452; margin: 1em 0;'>", unsafe_allow_html=True)
        display_summary(st.session_state.summary)
    else:
        # Main Upload View
        col1, col2, col3 = st.columns([1, 5, 1])
        
        with col1:
            st.write("")
        
        with col2:
            st.markdown(f"<h2 style='color:#21d4fd;'>Welcome, <span style='color:#ff9068'>{st.session_state.username}</span>! 👋</h2>", unsafe_allow_html=True)
            st.markdown("<div style='font-size:1.2em; color:#b721ff; font-weight:600;'>AI-Powered PDF Summarizer</div>", unsafe_allow_html=True)
        with col3:
            if st.button("Logout", type="secondary"):
                st.session_state.logged_in = False
                st.session_state.username = None
                st.rerun()
        st.markdown("<hr style='border:2px solid #ffd452; margin: 1em 0;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-size:1.1em; color:#ff4b1f; font-weight:500;'>Upload your PDF documents and get concise, intelligent summaries using local AI models.</div>", unsafe_allow_html=True)
        col1, col2 = st.columns([1, 2])
        with col1:
            st.subheader("📤 Upload PDF")
            uploaded_file = upload_pdf()
            if uploaded_file:
                st.success("✅ File uploaded successfully!")
        with col2:
            if uploaded_file is not None:
                with st.spinner("<span style='color:#b721ff;'>🔍 Extracting text from PDF...</span>"):
                    text = extract_text_from_pdf(uploaded_file)
                st.success("✅ Text extracted successfully!")
                with st.spinner("<span style='color:#ffd452;'>✂️ Chunking large text...</span>"):
                    chunks = chunk_text(text)
                st.success(f"✅ Text divided into {len(chunks)} manageable chunks!")
                with st.spinner("<span style='color:#21d4fd;'>🤖 Generating AI summary...</span>"):
                    try:
                        summary = summarize_text(chunks)
                        st.markdown("<div style='text-align:center; padding:20px;'><span style='font-size:1.5em; color:#21d4fd; font-weight:bold;'>✅ Summary Ready!</span></div>", unsafe_allow_html=True)
                        
                        # Store summary and navigate to summary page
                        st.session_state.summary = summary
                        st.session_state.show_summary_page = True
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Failed to generate summary. Please check if Ollama is running and try again.")
            else:
                st.info("📁 Please upload a PDF to get started.")