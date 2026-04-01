import streamlit as st
import json
from datetime import datetime
from rag_engine import RAGEngine

st.set_page_config(page_title="AI Tutor", layout="wide")

# Session state
if "rag" not in st.session_state:
    st.session_state.rag = RAGEngine()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "docs_loaded" not in st.session_state:
    st.session_state.docs_loaded = False

rag = st.session_state.rag

# Sidebar
with st.sidebar:
    st.title("🎓 AI Tutor (Groq)")

    api_key = st.text_input("Groq API Key", type="password")

    uploaded_files = st.file_uploader(
        "Upload TXT files",
        type=["txt"],
        accept_multiple_files=True
    )

    if uploaded_files:
        if st.button("Process Docs"):
            rag.process_documents(uploaded_files)
            st.session_state.docs_loaded = True
            st.success("Documents loaded!")

    if st.button("Load Demo Data"):
        rag.load_sample_documents()
        st.session_state.docs_loaded = True
        st.success("Demo data loaded!")

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# Main UI
st.title("🎓 AI Tutor with RAG (Groq)")
st.markdown("---")

# Chat history
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f"**🧑 You:** {msg['content']}")
    else:
        st.markdown(f"**🤖 AI:** {msg['content']}")

# Input
question = st.text_input("Ask something...")

if st.button("Ask"):
    if not api_key:
        st.warning("Enter API key!")
    elif not st.session_state.docs_loaded:
        st.warning("Upload docs first!")
    elif question.strip():

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.spinner("Thinking..."):
            response = rag.ask(question, api_key)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response["answer"]
        })

        st.rerun()

# Export
if st.session_state.chat_history:
    st.download_button(
        "Download Chat",
        data=json.dumps(st.session_state.chat_history, indent=2),
        file_name=f"chat_{datetime.now().strftime('%H%M')}.json"
    )