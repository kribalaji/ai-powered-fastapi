"""
Local AI Document Chat - FastAPI Backend
100% FREE - No OpenAI required
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="Local AI Document Chat",
    description="Chat with your documents using local AI",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class ChatRequest(BaseModel):
    question: str
    document_id: Optional[str] = None

class ChatResponse(BaseModel):
    answer: str
    sources: List[str] = []

# In-memory storage (will add database later)
documents = {}
chat_history = []

@app.get("/")
async def root():
    return {
        "message": "Local AI Document Chat API",
        "status": "running",
        "docs": "/docs"
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload a document (PDF, DOCX, TXT)"""
    try:
        content = await file.read()
        doc_id = f"doc_{len(documents) + 1}"
        
        documents[doc_id] = {
            "filename": file.filename,
            "content": content,
            "size": len(content)
        }
        
        return {
            "document_id": doc_id,
            "filename": file.filename,
            "size": len(content),
            "message": "Document uploaded successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
async def list_documents():
    """List all uploaded documents"""
    return {
        "documents": [
            {
                "id": doc_id,
                "filename": doc["filename"],
                "size": doc["size"]
            }
            for doc_id, doc in documents.items()
        ]
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with your documents"""
    # Simple response for now (will add Ollama later)
    answer = f"You asked: {request.question}\n\nThis is a placeholder. Ollama integration coming next!"
    
    chat_history.append({
        "question": request.question,
        "answer": answer
    })
    
    return ChatResponse(
        answer=answer,
        sources=["Document 1", "Document 2"]
    )

@app.get("/history")
async def get_history():
    """Get chat history"""
    return {"history": chat_history}

@app.delete("/documents/{doc_id}")
async def delete_document(doc_id: str):
    """Delete a document"""
    if doc_id in documents:
        del documents[doc_id]
        return {"message": "Document deleted"}
    raise HTTPException(status_code=404, detail="Document not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
