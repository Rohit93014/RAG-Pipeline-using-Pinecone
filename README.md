# 📚 RAG Pipeline using Pinecone + Gemini + Streamlit

A Retrieval-Augmented Generation (RAG) application built using **LangChain**, **Google Gemini**, **Pinecone Vector Database**, and **Streamlit**.

Users can upload one or more PDF documents, generate embeddings, store them in Pinecone, and ask questions based only on the uploaded documents.

---

# 🚀 Features

- 📄 Upload Multiple PDF Documents
- 🤖 Google Gemini 2.5 Flash LLM
- 🧠 HuggingFace Embeddings (all-MiniLM-L6-v2)
- 🌲 Pinecone Vector Database
- ✂️ Recursive Character Text Splitter
- 📌 Metadata Storage
- 🔍 Semantic Search
- 💬 Interactive Chat Interface using Streamlit
- 📑 Source Document & Page Reference
- ☁️ Hugging Face Deployment Ready
- 🐳 Docker Support

---

# 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini
- Pinecone
- HuggingFace Embeddings
- PyPDF
- Docker

---

# 📂 Project Structure

```text
RAG_Pinecone/
│
├── app.py
├── rag.py
├── utils.py
├── requirements.txt
├── Dockerfile
├── .gitignore
├── README.md
└── .env
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/RAG_Pinecone.git

cd RAG_Pinecone
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
PINECONE_API_KEY=YOUR_PINECONE_API_KEY
PINECONE_INDEX_NAME=rag-pipeline
```

> Gemini API Key is entered directly from the Streamlit UI.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Application will be available at

```
http://localhost:8501
```

---

# 🧠 How It Works

1. Upload PDF document(s)
2. Split the document into chunks
3. Generate embeddings using HuggingFace
4. Store embeddings in Pinecone
5. Retrieve the most relevant chunks
6. Send retrieved context to Gemini
7. Generate accurate answers
8. Display source document information

---

# 📊 Metadata Example

Each chunk is stored with metadata.

```json
{
  "document_name": "AI_ML_Sample.pdf",
  "page": 12,
  "chunk_id": 45
}
```

This metadata helps identify the source of every retrieved answer.

---

# 📸 Application Workflow

```text
Upload PDF
      │
      ▼
Load Documents
      │
      ▼
Split into Chunks
      │
      ▼
Generate Embeddings
      │
      ▼
Store in Pinecone
      │
      ▼
Retriever
      │
      ▼
Gemini LLM
      │
      ▼
Generate Answer
```

---

# 🐳 Docker

Build Docker Image

```bash
docker build -t rag-pinecone .
```

Run Container

```bash
docker run -p 8501:8501 \
-e PINECONE_API_KEY=YOUR_PINECONE_API_KEY \
-e PINECONE_INDEX_NAME=rag-pipeline \
rag-pinecone
```

---

# ☁️ Hugging Face Deployment

1. Create a Streamlit Space.
2. Upload the project files.
3. Add the following Secret:

```
PINECONE_API_KEY
PINECONE_INDEX_NAME
```

4. Click Restart Space.

---

# 📦 Requirements

- Python 3.11+
- Streamlit
- LangChain
- Pinecone
- Google Gemini API
- HuggingFace Embeddings

---

# 👨‍💻 Author

**Rohit**

AI/ML Engineer

---

# 📜 License

This project is developed for educational and learning purposes.
