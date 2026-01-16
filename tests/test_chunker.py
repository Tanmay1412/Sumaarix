import pytest
from src.core.chunker import chunk_text

def test_chunk_text():
    text = "This is a test text. " * 100
    chunks = chunk_text(text)
    assert len(chunks) > 1