import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma:2b")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Optimization settings for faster summarization
MAX_PDF_CHUNKS = 3  # Only process first 3 chunks (FAST!)
MAX_TEXT_LENGTH = 20000  # Limit total text to 20K characters (much faster)
MAX_PDF_SIZE_MB = 5  # Warn if PDF is larger than 5MB