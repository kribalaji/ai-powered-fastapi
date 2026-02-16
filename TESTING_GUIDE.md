# 🧪 COMPLETE TESTING GUIDE

## 🚀 Quick Test (2 minutes)

### Step 1: Start the API
```bash
cd C:\Users\user\Downloads\ai-powered-fastapi-app
python backend/main.py
```

### Step 2: Run Basic Test
```bash
# In a new terminal:
python test_api.py
```

---

## 📊 Comprehensive Testing (5 minutes)

### Step 1: Generate Test Data
```bash
python generate_test_data.py
```

This creates 5 test documents:
- `ai_overview.txt` - AI concepts
- `python_guide.txt` - Python programming
- `fastapi_tutorial.txt` - FastAPI guide
- `ml_basics.txt` - Machine learning
- `data_science.txt` - Data science

### Step 2: Upload Test Data
```bash
python test_upload_all.py
```

### Step 3: Run Comprehensive Tests
```bash
python test_comprehensive.py
```

---

## 🌐 Browser Testing

### Option 1: Interactive API Docs (Recommended)
1. Open: http://localhost:8000/docs
2. Try each endpoint:
   - Click "Try it out"
   - Fill in parameters
   - Click "Execute"
   - See response

### Option 2: Manual Testing

**Upload a file:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@test_data/ai_overview.txt"
```

**List documents:**
```bash
curl http://localhost:8000/documents
```

**Chat:**
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d "{\"question\": \"What is AI?\"}"
```

---

## 📝 Test Scenarios

### Scenario 1: Single Document Upload
```python
import requests

# Upload
with open("test_data/ai_overview.txt", "rb") as f:
    response = requests.post(
        "http://localhost:8000/upload",
        files={"file": f}
    )
print(response.json())
```

### Scenario 2: Multiple Documents
```python
files = ["ai_overview.txt", "python_guide.txt", "ml_basics.txt"]

for filename in files:
    with open(f"test_data/{filename}", "rb") as f:
        response = requests.post(
            "http://localhost:8000/upload",
            files={"file": f}
        )
    print(f"Uploaded: {filename}")
```

### Scenario 3: Chat Conversation
```python
questions = [
    "What is artificial intelligence?",
    "Explain machine learning",
    "What are the types of ML?",
    "List Python frameworks",
    "What is FastAPI?"
]

for q in questions:
    response = requests.post(
        "http://localhost:8000/chat",
        json={"question": q}
    )
    print(f"Q: {q}")
    print(f"A: {response.json()['answer']}\n")
```

### Scenario 4: Document Management
```python
# List all
response = requests.get("http://localhost:8000/documents")
docs = response.json()["documents"]

# Delete one
doc_id = docs[0]["id"]
response = requests.delete(f"http://localhost:8000/documents/{doc_id}")

# Verify
response = requests.get("http://localhost:8000/documents")
print(f"Remaining: {len(response.json()['documents'])}")
```

---

## ✅ Test Checklist

### Basic Functionality
- [ ] API starts without errors
- [ ] Health endpoint responds
- [ ] Root endpoint returns message
- [ ] API docs accessible at /docs

### File Upload
- [ ] Upload single file
- [ ] Upload multiple files
- [ ] Handle different file types
- [ ] Return correct document ID
- [ ] Store file metadata

### Document Management
- [ ] List all documents
- [ ] Get document by ID
- [ ] Delete document
- [ ] Handle non-existent documents

### Chat Functionality
- [ ] Send question
- [ ] Receive answer
- [ ] Chat with specific document
- [ ] Multiple questions
- [ ] Chat history saved

### Error Handling
- [ ] Invalid file upload
- [ ] Missing parameters
- [ ] Non-existent document ID
- [ ] Malformed requests

---

## 🐛 Troubleshooting

### API won't start
```bash
# Check if port is in use
netstat -ano | findstr :8000

# Use different port
# Edit backend/main.py:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Test scripts fail
```bash
# Install dependencies
pip install requests

# Check API is running
curl http://localhost:8000/health
```

### Upload fails
```bash
# Check file exists
dir test_data

# Generate test data
python generate_test_data.py
```

---

## 📊 Expected Results

### test_api.py
```
✓ API is running!
✓ Health check passed
✓ Chat endpoint working
```

### test_comprehensive.py
```
✓ All 10 tests passed!
✓ 7 endpoints tested
✓ 2 documents uploaded
✓ 5 chat messages sent
```

### test_upload_all.py
```
✓ Uploaded: 5/5 files
✓ All documents available
```

---

## 🎯 Next Steps

After testing:
1. ✅ API works correctly
2. ✅ File upload functional
3. ✅ Chat endpoint ready
4. 🔄 Add Ollama (local AI)
5. 🔄 Add document processing
6. 🔄 Add vector database
7. 🔄 Build frontend

---

## 📚 Test Files Summary

| File | Purpose | Time |
|------|---------|------|
| test_api.py | Quick health check | 30s |
| generate_test_data.py | Create test documents | 10s |
| test_upload_all.py | Upload all documents | 30s |
| test_comprehensive.py | Full API testing | 1min |

**Total testing time: 2-3 minutes**

---

Ready to test? Run:
```bash
python generate_test_data.py
python test_upload_all.py
python test_comprehensive.py
```

🎉 Happy Testing!
