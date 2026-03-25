import streamlit as st
import pdfplumber
from sentence_transformers import SentenceTransformer, CrossEncoder
import numpy as np
from groq import Groq


# Page Config

st.set_page_config(page_title="SmartNotes", layout="centered")
st.title("SmartNotes")
st.write("Upload your notes and ask questions!")
st.divider()


# Load Models

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer("BAAI/bge-base-en-v1.5")

@st.cache_resource
def load_reranker():
    return CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

embedding_model = load_embedding_model()
reranker = load_reranker()


# Groq Client (Free)

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# Helper: Chunk Text

def chunk_text(text, chunk_size=500, overlap=100):
    words = text.split()
    chunks = []
    start = 0
    chunk_words = chunk_size // 5
    overlap_words = overlap // 5

    while start < len(words):
        end = min(start + chunk_words, len(words))
        chunk = " ".join(words[start:end])
        if len(chunk.strip()) > 30:
            chunks.append(chunk.strip())
        start += chunk_words - overlap_words

    return chunks


# Helper: Generate Answer via Groq

def generate_answer(query: str, context_chunks: list) -> str:
    context = "\n\n".join(context_chunks)
    prompt = f"""You are a helpful study assistant for students.
Answer the student's question using ONLY the context provided below.
If the answer is not in the context, say "I couldn't find that in your notes."
Be clear, concise, and well-structured. If listing items, use bullet points.

Context:
{context}

Question: {query}

Answer:"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # best free model on Groq
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.2
    )
    return response.choices[0].message.content


# Upload PDF

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:
    st.info("Tip: Ask clear questions like 'What are the types of search in IR?'")

    # Extract text
    with pdfplumber.open(uploaded_file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""

    if not text.strip():
        st.error("Could not extract text from this PDF. It may be scanned/image-based.")
        st.stop()

    # Chunk the text
    chunks = chunk_text(text, chunk_size=500, overlap=100)
    st.caption(f"Document split into {len(chunks)} chunks.")

    # Embed all chunks
    chunk_embeddings = embedding_model.encode(
        chunks, show_progress_bar=False, normalize_embeddings=True
    )

   
    # User Query
  
    query = st.text_input("Ask a question from your notes:")

    if query:
        with st.spinner("Searching your notes..."):
            query_embedding = embedding_model.encode(
                [f"Represent this sentence for searching relevant passages: {query}"],
                normalize_embeddings=True
            )

            # Retrieve top-10, then rerank to top-3
            similarities = np.dot(chunk_embeddings, query_embedding.T).flatten()
            top_10_indices = np.argsort(similarities)[-10:][::-1]
            top_10_chunks = [chunks[i] for i in top_10_indices]

            rerank_scores = reranker.predict([(query, chunk) for chunk in top_10_chunks])
            top_3_local = np.argsort(rerank_scores)[-3:][::-1]
            top_3_chunks = [top_10_chunks[i] for i in top_3_local]

        with st.spinner("Generating answer..."):
            answer = generate_answer(query, top_3_chunks)

        st.subheader("Answer:")
        st.write(answer)

        with st.expander("Show retrieved context"):
            for i, chunk in enumerate(top_3_chunks):
                st.markdown(f"**Chunk {i+1}:**")
                st.write(chunk)
                st.divider()
