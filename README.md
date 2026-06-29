# 🤖 Enterprise Document QnA Chatbot Using RAG

An AI-powered **Retrieval-Augmented Generation (RAG)** application that enables users to upload enterprise documents and ask natural language questions based on their content. Instead of relying solely on the Large Language Model (LLM), the application retrieves the most relevant information from uploaded documents and generates accurate, context-aware responses grounded in the retrieved content.

The project follows a **FastAPI + Streamlit** architecture, where **FastAPI** handles document processing, embeddings, vector storage, and question answering, while **Streamlit** provides an intuitive chatbot interface for users.

---

# 🚀 Features

- 📄 Upload and process multiple document formats
  - PDF (.pdf)
  - Word (.docx)
  - Text (.txt)

- 📚 Automatic document preprocessing
  - Document loading
  - Text extraction
  - Text cleaning
  - Intelligent text chunking

- 🔍 Semantic Search
  - HuggingFace Embeddings
  - ChromaDB Vector Database
  - Similarity Search

- 🤖 AI-powered Question Answering
  - Retrieves relevant document chunks
  - Uses Groq LLM (`openai/gpt-oss-20b`)
  - Generates context-aware responses

- 📑 Source Attribution
  - Displays the source document
  - Displays the page number from which the answer was retrieved

- 💬 Interactive Chat Interface
  - Chat history
  - Real-time responses
  - Simple and responsive UI

- 🏗️ Modular Architecture
  - Separate frontend and backend
  - Easy to maintain and extend

---

# 🏛️ Project Architecture

```
                     User
                       │
                       ▼
              Upload Documents
                       │
                       ▼
               Document Loader
                       │
                       ▼
                 Text Cleaning
                       │
                       ▼
                  Text Splitter
                       │
                       ▼
             HuggingFace Embeddings
                       │
                       ▼
              Chroma Vector Database
                       │
         ┌─────────────┴─────────────┐
         │                           │
         ▼                           ▼
   User Question             Similarity Search
         │                           │
         └─────────────┬─────────────┘
                       ▼
               Relevant Chunks
                       │
                       ▼
                  Groq LLM
                       │
                       ▼
     Final Answer + Source + Page Number
```

---

# 📂 Project Structure

```text
DOCUMENT_QNA_CHATBOT_USING_RAG/
│
├── backend/
│   ├── Chroma_db/                # Stores vector embeddings
│   ├── uploaded_files/           # Uploaded documents
│   ├── .env                      # Environment variables
│   ├── config.py                 # Project configuration
│   ├── document_load.py          # Document loading logic
│   ├── fastapi_app.py            # FastAPI backend
│   ├── prompts.py                # Prompt templates
│   ├── rag_app.py                # RAG pipeline
│   ├── requirements.txt          # Backend dependencies
│   ├── splitter.py               # Text chunking
│   ├── utils.py                  # Utility functions
│   └── vector_db.py              # ChromaDB & embedding logic
│
├── frontend/
│   └── app.py                    # Streamlit frontend
│
├── execution_workflow.md
├── README.md
├── run.bat
├── start.sh
└── .gitattributes
```

---

# 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- FastAPI
- Python

### AI / LLM
- LangChain
- ChatGroq


### Embeddings
- HuggingFace Embeddings
- sentence-transformers/all-MiniLM-L6-v2

### Vector Database
- ChromaDB

### Document Processing
- PyPDF
- python-docx
- TextLoader

---

# 🛠️ Prerequisites

Before running the project, ensure you have the following installed:

- Python **3.8 or later**
- A **Groq API Key**

Create a `.env` file inside the **backend** folder and add:

```env
GROQ_API_KEY=your_groq_api_key
```

You can generate your API key from the **Groq Console**.

---

# ⚙️ Setup and Installation

## 1. Clone the Repository

```bash
git clone https://github.com/Yash9130/DOCUMENT_QNA_CHATBOT_USING_RAG.git
```

```bash
cd DOCUMENT_QNA_CHATBOT_USING_RAG
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 3. Configure Environment Variables

Create a `.env` file inside the **backend** folder:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## 4. Install Dependencies

Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Install frontend dependencies:

```bash
pip install streamlit requests
```

> **Note:** The provided `run.bat` script uses the project's virtual environment. Ensure all required packages are installed in that environment before running the application.

---

# ▶️ Running the Application

## Windows

Simply run:

```powershell
.\run.bat
```

or

```powershell
run.bat
```

---

## Linux / macOS

Make the script executable:

```bash
chmod +x start.sh
```

Run:

```bash
./start.sh
```

---

After starting the application:

**FastAPI Backend**

```
http://localhost:8000
```

**Streamlit Frontend**

```
http://localhost:8501
```

---

# 🔄 Workflow

### Step 1

Upload one or more documents.

↓

### Step 2

The application extracts text from the uploaded documents.

↓

### Step 3

The extracted text is cleaned and divided into smaller chunks.

↓

### Step 4

Embeddings are generated using the HuggingFace embedding model.

↓

### Step 5

Embeddings are stored inside ChromaDB.

↓

### Step 6

The user asks a question.

↓

### Step 7

The retriever performs semantic similarity search.

↓

### Step 8

The most relevant chunks are passed to the Groq LLM.

↓

### Step 9

The LLM generates an answer using the retrieved context.

↓

### Step 10

The application displays:

- Generated Answer
- Source Document
- Page Number

---

# 💡 Example

### User Question

```
What is the company's leave policy?
```

### Answer

```
Employees are entitled to annual paid leave as defined in the HR policy. Unused leave may be carried forward according to company guidelines.
```

### Source

```
Document:
HR Policy.pdf

Page:
12
```

---

# 🎯 Future Enhancements

- Hybrid Search (BM25 + Vector Search)
- Reranking Models
- OCR Support for Scanned PDFs
- Conversation Memory
- User Authentication
- Feedback Mechanism
- Streaming Responses
- Evaluation Metrics
- Multi-document Summarization
- Input & Output Guardrails

---

# 🛠️ Skills Demonstrated

- Retrieval-Augmented Generation (RAG)
- LangChain
- FastAPI
- Streamlit
- ChromaDB
- HuggingFace Embeddings
- Semantic Search
- Vector Databases
- Prompt Engineering
- LLM Integration
- Document Processing
- REST API Development
- Python Backend Development

---

# 👨‍💻 Author

**Yash Telrandhe**

AI/ML Engineer

