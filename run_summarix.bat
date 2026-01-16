@echo off
echo Starting Ollama server...
start "Ollama Server" "C:\Users\HP\AppData\Local\Programs\Ollama\ollama.exe" serve

echo Waiting for Ollama to start...
timeout /t 3

echo Starting Summarix PDF Summarizer...
cd /d "c:\Users\HP\OneDrive\Desktop\internship project\summarix"
streamlit run src/streamlit_app.py --server.port=8513

pause
