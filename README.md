# 📚 SmartNotes

SmartNotes is an AI-powered study assistant that helps you **upload your notes (PDFs)** and **ask questions directly from them**. It uses modern NLP techniques like embeddings, reranking, and LLMs to give accurate, context-based answers.

---

## 🚀 Features

* 📄 Upload PDF notes
* 🔍 Semantic search using embeddings
* 🎯 Intelligent reranking for better answers
* 🤖 AI-generated answers using Groq (LLM)
* 📌 Context-aware responses (answers only from your notes)
* ⚡ Fast and interactive UI with Streamlit

---

## 🛠️ Tech Stack

* **Frontend/UI**: Streamlit
* **PDF Processing**: pdfplumber
* **Embeddings**: SentenceTransformers (`BAAI/bge-base-en-v1.5`)
* **Reranking**: CrossEncoder (`ms-marco-MiniLM-L-6-v2`)
* **LLM**: Groq (LLaMA 3.3 70B)
* **Language**: Python

---

## 📂 Project Structure

```
SmartNotes/
│── app.py
│── README.md
│── SmartNotes.pptx
```

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/SmartNotes.git
cd SmartNotes
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt`, install manually:

```bash
pip install streamlit pdfplumber sentence-transformers numpy groq
```

---

## 🔑 Setup API Key

Create a `.streamlit/secrets.toml` file:

```
GROQ_API_KEY = "your_api_key_here"
```

Get your API key from Groq.

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 💡 How It Works

1. Upload a PDF
2. Text is extracted and split into chunks
3. Each chunk is converted into embeddings
4. User query is matched with relevant chunks
5. Top results are reranked for accuracy
6. LLM generates a final answer using selected context

---

## 🧠 Example Questions

* "What are the types of search in IR?"
* "Explain the concept of machine learning"
* "List key points from chapter 2"

---

## ⚠️ Limitations

* Works best with **text-based PDFs** (not scanned)
* Answers are limited to uploaded content
* Large PDFs may take longer to process

---

## 🌟 Future Improvements

* Support for DOCX / PPT uploads
* Chat history
* Highlight answers in PDF
* Multi-document search

---

## 🤝 Contributing

Feel free to fork this repo and improve it!

---


## 🙌 Acknowledgements

* SentenceTransformers
* Streamlit
* Groq API
* 

---
