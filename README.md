# Summarix

A PDF and document summarizer using local LLMs like Ollama, built with Streamlit, Python, PyPDF2, and LangChain.

## Features

- Upload PDF files
- Extract text using PyPDF2
- Chunk large documents with LangChain
- Generate concise summaries using Ollama LLM
- Attractive Streamlit UI

## Installation

1. Install dependencies:
   pip install -r requirements.txt

2. Install Ollama and pull a model, e.g.:
   ollama pull llama2

3. Run the app:
   streamlit run src/streamlit_app.py

## Usage

Upload a PDF, and get a summary.