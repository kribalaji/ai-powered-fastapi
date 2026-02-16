# 🚀 Local AI Document Chat

Chat with your documents using **100% FREE** local AI - No OpenAI required!

## ✨ Features

- 📄 Upload PDF, DOCX, TXT files
- 💬 Chat with your documents using local AI
- 🔒 100% Private - data never leaves your computer
- 💰 $0 cost - no API fees
- ⚡ Fast responses with local LLM
- 📚 Multiple document support
- 🎯 Source citations

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **AI**: Ollama (Local LLM)
- **Vector DB**: ChromaDB
- **Embeddings**: Sentence Transformers
- **Frontend**: React + TypeScript (coming soon)

## 📋 Prerequisites

- Python 3.10+
- 8GB RAM minimum (16GB recommended)
- 10GB free disk space

## 🚀 Quick Start

### Step 1: Install Ollama

**Windows:**
```bash
# Download from: https://ollama.ai/download
# Or use winget:
winget install Ollama.Ollama
```

**Mac/Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Pull AI Model

```bash
# Pull Llama 3.2 (3GB)
ollama pull llama3.2

# Or try Mistral (4GB)
ollama pull mistral

# Or Phi-3 (2GB - smaller, faster)
ollama pull phi3
```

### Step 3: Install Python Dependencies

```bash
cd ai-powered-fastapi-app
pip install -r requirements.txt
```

### Step 4: Run the API

```bash
cd backend
python main.py
```

API will be available at: http://localhost:8000

### Step 5: Test the API

Open your browser: http://localhost:8000/docs

You'll see interactive API documentation!

## 📖 API Endpoints

### Upload Document
```bash
POST /upload
Content-Type: multipart/form-data

# Example with curl:
curl -X POST "http://localhost:8000/upload" \
  -F "file=@document.pdf"
```

### Chat
```bash
POST /chat
Content-Type: application/json

{
  "question": "What is this document about?",
  "document_id": "doc_1"
}
```

### List Documents
```bash
GET /documents
```

### Get Chat History
```bash
GET /history
```

## 🎯 Usage Example

```python
import requests

# Upload document
with open("document.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/upload",
        files={"file": f}
    )
doc_id = response.json()["document_id"]

# Ask question
response = requests.post(
    "http://localhost:8000/chat",
    json={
        "question": "Summarize this document",
        "document_id": doc_id
    }
)
print(response.json()["answer"])
```

## 📁 Project Structure

```
ai-powered-fastapi-app/
├── backend/
│   ├── main.py              # FastAPI app
│   ├── services/            # Business logic (coming)
│   ├── models/              # Database models (coming)
│   └── config.py            # Settings (coming)
├── frontend/                # React app (coming)
├── data/                    # Vector database
├── uploads/                 # Uploaded files
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 Configuration

Create `.env` file:

```env
# Ollama
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3.2

# API
API_HOST=0.0.0.0
API_PORT=8000

# Vector DB
CHROMA_PERSIST_DIR=./data/chroma
```

## 🎓 Next Steps

### Phase 1: ✅ Basic API (DONE)
- [x] FastAPI setup
- [x] File upload
- [x] Basic endpoints

### Phase 2: 🔄 AI Integration (NEXT)
- [ ] Ollama integration
- [ ] Document processing (PDF, DOCX)
- [ ] Text chunking
- [ ] Embeddings generation

### Phase 3: 📊 Vector Database
- [ ] ChromaDB setup
- [ ] Store embeddings
- [ ] Semantic search
- [ ] Context retrieval

### Phase 4: 💬 Chat System
- [ ] RAG implementation
- [ ] Context-aware responses
- [ ] Source citations
- [ ] Chat history

### Phase 5: 🎨 Frontend
- [ ] React UI
- [ ] File upload interface
- [ ] Chat interface
- [ ] Document management

## 🐛 Troubleshooting

### Ollama not found
```bash
# Check if Ollama is running:
ollama list

# Start Ollama service:
ollama serve
```

### Port already in use
```bash
# Change port in main.py:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Import errors
```bash
# Reinstall dependencies:
pip install -r requirements.txt --upgrade
```

## 📚 Learning Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Ollama Docs](https://ollama.ai/docs)
- [ChromaDB Docs](https://docs.trychroma.com/)
- [RAG Tutorial](https://python.langchain.com/docs/use_cases/question_answering/)

## 💡 Tips

1. **Start small**: Use Phi-3 (2GB) for testing
2. **GPU**: Ollama uses GPU automatically if available
3. **Memory**: Close other apps for better performance
4. **Models**: Try different models for different tasks

## 🎯 What You're Learning

- ✅ FastAPI (async web framework)
- ✅ Local LLMs (Ollama)
- ✅ RAG architecture
- ✅ Vector databases
- ✅ Document processing
- ✅ API design
- ✅ Python best practices

## 🚀 Ready to Continue?

Run the API and test it:
```bash
python backend/main.py
```

Then open: http://localhost:8000/docs

**Next**: We'll add Ollama integration and document processing!

---

**Status**: ✅ Phase 1 Complete - Basic API Running
**Next**: 🔄 Phase 2 - AI Integration
