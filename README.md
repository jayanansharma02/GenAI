# 🤖 Conversational RAG Chatbot

A **Conversational Retrieval-Augmented Generation (RAG)** chatbot built using **LangChain**, **ChromaDB**, **OpenAI Embeddings**, and **GPT-4.1 Mini**.

The chatbot retrieves relevant information from your custom documents using semantic search and generates context-aware responses while maintaining conversation history for follow-up questions.

---

## 🚀 Features

- 📄 Document-based Question Answering
- 🧩 Intelligent Document Chunking
- 🧠 OpenAI Embeddings
- 🗂️ Persistent ChromaDB Vector Database
- 🔍 Semantic Search using Vector Embeddings
- 🤖 GPT-4.1 Mini Integration
- 💬 Multi-turn Conversation Support
- 📚 Context-aware Responses
- ⚡ Fast Retrieval using ChromaDB
- 🔄 Reusable Vector Database (No Re-indexing Required)

---

## 🏗️ Architecture

```text
                  User Question
                        │
                        ▼
              Chat History + Question
                        │
                        ▼
          Semantic Search (Retriever)
                        │
                        ▼
             ChromaDB Vector Store
                        │
                        ▼
            Relevant Document Chunks
                        │
                        ▼
                  GPT-4.1 Mini
                        │
                        ▼
                 Contextual Response
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| LangChain | LLM Orchestration |
| OpenAI GPT-4.1 Mini | Language Model |
| OpenAI Embeddings | Text Embeddings |
| ChromaDB | Vector Database |
| Streamlit | User Interface (Optional) |
| Dotenv | Environment Variables |

---

# 📂 Project Structure

```
Conversational-RAG-Chatbot/
│
├── app.py                 # Chatbot
├── ingest.py              # Create ChromaDB
├── text.txt               # Sample document
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── screenshots/
│     ├── chatbot.png
│     └── architecture.png
│
└── chroma_db_practice_v1/
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Conversational-RAG-Chatbot.git

cd Conversational-RAG-Chatbot
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root.

```text
OPENAI_API_KEY=YOUR_OPENAI_API_KEY
```

---

# 📑 Create the Vector Database

Run the ingestion script only once.

```bash
python ingest.py
```

This will:

- Load the document
- Split the document into chunks
- Generate embeddings
- Store embeddings in ChromaDB

---

# ▶️ Run the Application

Terminal Version

```bash
python app.py
```

If using Streamlit

```bash
streamlit run app.py
```

---

# 💬 Example

```
You:
What is Green Valley University?

Assistant:
Green Valley University was founded in 1984 and currently enrolls approximately 18,000 students.

---------------------------------------------

You:
How many students does it have?

Assistant:
Green Valley University currently has approximately 18,000 students.
```

---

# 🔄 Workflow

```
Document
    │
    ▼
Text Loader
    │
    ▼
Text Splitter
    │
    ▼
OpenAI Embeddings
    │
    ▼
ChromaDB
    │
    ▼
Retriever
    │
    ▼
Relevant Context
    │
    ▼
GPT-4.1 Mini
    │
    ▼
Answer
```

---

# 🌟 Features Demonstrated

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Conversational Memory
- Prompt Engineering
- Vector Search
- Contextual Question Answering
- Persistent Vector Database

---

# 📈 Future Improvements

- ✅ History-Aware Retrieval
- ✅ Source Citations
- ✅ PDF Upload Support
- ✅ DOCX Upload Support
- ✅ Multiple Document Support
- ✅ Hybrid Search
- ✅ Reranking
- ✅ Streaming Responses
- ✅ Streamlit Chat Interface
- ✅ Docker Support
- ✅ FastAPI Backend
- ✅ Cloud Deployment

---

# 📦 Requirements

```text
langchain
langchain-openai
langchain-community
langchain-chroma
chromadb
openai
streamlit
python-dotenv
tiktoken


# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.



# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

Jayansh Sharma

Data Analyst | Python Developer | Generative AI Enthusiast

Currently exploring:

- Retrieval-Augmented Generation (RAG)
- Agentic AI
- LangChain
- LLM Applications
- AI Automation



**LinkedIn:** https://www.linkedin.com/in/YOUR-LINKEDIN/

**GitHub:** https://github.com/YOUR_USERNAME
