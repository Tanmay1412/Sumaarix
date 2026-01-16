import streamlit as st
from core.llm_client import get_llm
from configs.settings import MAX_PDF_CHUNKS

def summarize_text(chunks):
    llm = get_llm()
    
    # Limit chunks to first 3 for MAXIMUM speed
    if len(chunks) > MAX_PDF_CHUNKS:
        chunks = chunks[:MAX_PDF_CHUNKS]
    
    summaries = []
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for idx, chunk in enumerate(chunks):
        # Update progress
        progress = (idx + 1) / len(chunks)
        progress_bar.progress(progress)
        status_text.text(f"Summarizing {idx + 1}/{len(chunks)}...")
        
        # SUPER SHORT prompt for fastest response
        prompt = f"Briefly summarize in 1-2 sentences: {chunk[:500]}"
        try:
            summary = llm.invoke(prompt)
            if "Error:" in str(summary):
                st.error(f"❌ Failed to generate summary: {summary}")
                raise Exception(summary)
            summaries.append(str(summary).strip())
        except Exception as e:
            st.error(f"❌ Error generating summary: {str(e)}")
            raise
    
    progress_bar.empty()
    status_text.empty()
    
    return ' '.join(summaries)