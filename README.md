# 🎓 AI Tutor System Using RAG (Retrieval-Augmented Generation)

**Generative AI-2 Project | Shoolini University | 2026**

## 📌 Project Description

An intelligent AI Tutor that lets students upload their study materials (PDFs/TXT) and ask questions. The system uses **Retrieval-Augmented Generation (RAG)** to find relevant content from uploaded documents and generate accurate, grounded answers using **Google Gemini LLM**.

## 🏗 System Architecture

```
User Query
    ↓
Document Retrieval (TF-IDF Cosine Similarity)
    ↓
Context Assembly (Top-K chunks)
    ↓
RAG Prompt → Google Gemini 1.5 Flash
    ↓
Grounded Answer + Source Citations
```

## 🚀 How to Run

### Option 1: Streamlit GUI (Recommended)
```bash
pip install -r requirements.txt
streamlit run app.py
```
Open browser at `http://localhost:8501`

### Option 2: Jupyter Notebook
```bash
jupyter notebook AI_Tutor_RAG_Notebook.ipynb
```

### Option 3: Google Colab
Upload all files to Colab, then run:
```python
!pip install streamlit requests PyPDF2 pyngrok -q
!streamlit run app.py &
from pyngrok import ngrok
print(ngrok.connect(8501))
```

## 🔑 Setup

1. Get a **FREE** Gemini API key at: https://makersuite.google.com/app/apikey
2. Enter the key in the sidebar of the Streamlit app
3. Upload your study material PDFs or TXT files
4. Start asking questions!

**No API key?** Use **Demo Mode** — load sample CS/AI notes and get basic answers!

## 📁 File Structure

```
ai_tutor_rag/
├── app.py                        # Streamlit GUI (main entry point)
├── rag_engine.py                 # RAG core: chunking, retrieval, LLM
├── AI_Tutor_RAG_Notebook.ipynb   # Jupyter Notebook demo
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## ✨ Features

- 📄 **Document Upload**: PDF and TXT support
- 🔍 **Semantic Search**: TF-IDF based retrieval (no paid vector DB!)
- 🤖 **LLM Integration**: Google Gemini 1.5 Flash
- 💬 **Chat Interface**: Multi-turn conversation with history
- 📌 **Source Citations**: Shows which document answered your question
- 🎯 **Quiz Mode**: AI generates quiz questions from your material
- 📥 **Export**: Download chat history as JSON
- 🌙 **Dark Theme**: Professional academic UI

## 📊 Evaluation Criteria

| Criteria | Score | Implementation |
|----------|-------|----------------|
| LLM / Deep Learning Model | /20 | Google Gemini 1.5 Flash via REST API |
| GUI Functionality | ✅ | Streamlit dark academic theme |
| Code Quality | ✅ | Modular, documented, error-handled |
| Documentation | ✅ | README + Notebook + inline comments |
| Innovation | ✅ | Custom TF-IDF (no external vector DB) |
| Real-world Problem | ✅ | Student study assistant |

## 👥 Generative AI Concepts Used

1. **Retrieval-Augmented Generation (RAG)** — Main architecture
2. **Text Generation** — Gemini LLM generates answers
3. **Summarization** — Condenses study material
4. **Chatbot** — Multi-turn conversation interface
5. **Prompt Engineering** — RAG prompts, quiz prompts

## 🔧 Tech Stack

- **Language**: Python 3.10+
- **GUI**: Streamlit
- **LLM**: Google Gemini 1.5 Flash
- **Vector Store**: Custom TF-IDF (no FAISS/ChromaDB needed)
- **PDF Parsing**: PyPDF2

---
*Shoolini University | Generative AI-2 | Max Marks: 30*
"# GENRATIVE-AI-PROJECT" 
