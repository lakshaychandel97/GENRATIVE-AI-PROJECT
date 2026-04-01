from groq import Groq


class RAGEngine:
    def __init__(self):
        self.documents = []

    # ─────────────────────────────
    # Process Uploaded Files
    # ─────────────────────────────
    def process_documents(self, files):
        self.documents = []

        for file in files:
            text = file.read().decode("utf-8", errors="ignore")
            chunks = self.split_text(text)
            self.documents.extend(chunks)

    # ─────────────────────────────
    # Demo Data
    # ─────────────────────────────
    def load_sample_documents(self):
        sample_text = """
Machine Learning is a subset of Artificial Intelligence.
Neural Networks are inspired by the human brain.
Deep Learning is a part of Machine Learning.
Gradient Descent is used to optimize models.
"""
        self.documents = self.split_text(sample_text)

    # ─────────────────────────────
    # Split Text into Chunks
    # ─────────────────────────────
    def split_text(self, text, chunk_size=300):
        return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]

    # ─────────────────────────────
    # Retrieve Relevant Docs
    # ─────────────────────────────
    def retrieve(self, query):
        query_words = query.lower().split()
        scored_docs = []

        for doc in self.documents:
            score = sum(word in doc.lower() for word in query_words)
            if score > 0:
                scored_docs.append((score, doc))

        scored_docs.sort(reverse=True, key=lambda x: x[0])

        return [doc for _, doc in scored_docs[:3]]

    # ─────────────────────────────
    # Ask (Groq API)
    # ─────────────────────────────
    def ask(self, query, api_key):
        try:
            client = Groq(api_key=api_key)

            context_docs = self.retrieve(query)
            context = "\n\n".join(context_docs) if context_docs else "No context found."

            prompt = f"""
You are an AI Tutor. Explain clearly.

Context:
{context}

Question:
{query}
"""

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # ✅ updated model
                messages=[
                    {"role": "system", "content": "You are a helpful AI tutor."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )

            return {
                "answer": response.choices[0].message.content,
                "sources": context_docs
            }

        except Exception as e:
            return {
                "answer": f"❌ Error: {str(e)}",
                "sources": []
            }

    # ─────────────────────────────
    # Stats (Optional)
    # ─────────────────────────────
    def get_stats(self):
        return {
            "chunks": len(self.documents),
            "files": 1 if self.documents else 0
        }