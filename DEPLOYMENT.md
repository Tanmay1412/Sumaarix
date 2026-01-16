# Summarix - AI PDF Summarizer

## Deployment Instructions

### Deploy to Railway.app (FREE & EASIEST)

1. **Create Railway Account:**
   - Go to https://railway.app
   - Sign up (free, no credit card needed)

2. **Deploy from GitHub:**
   - Push your project to GitHub
   - Connect Railway to your GitHub
   - Select this repo
   - Railway auto-detects and deploys!

3. **Environment Variables (if needed):**
   ```
   OLLAMA_MODEL=gemma:2b
   OLLAMA_BASE_URL=http://localhost:11434
   ```

4. **Your Public URL:** Railway gives you a `.railway.app` domain
   - Share this with teachers & friends
   - Works worldwide!

### Alternative: Render.com
- Similar to Railway
- Also FREE with auto-deployment

### Local Development:
```bash
streamlit run src/streamlit_app.py --server.port=8000 --server.address=0.0.0.0
```

---

## Features:
✅ User Authentication (Login/Signup)
✅ PDF Upload & Text Extraction
✅ AI Summarization (Ollama)
✅ Fast Processing
✅ Beautiful UI
✅ Network Sharing Ready

---

Built with: Streamlit, PyPDF2, Ollama, LangChain, Python
