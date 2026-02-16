# ⚡ HOW TO TEST - SUPER QUICK GUIDE

## 🚀 3-Step Testing (2 Minutes)

### Step 1: Start API (30 seconds)
```bash
cd C:\Users\user\Downloads\ai-powered-fastapi-app
python backend/main.py
```

Wait for: `Uvicorn running on http://0.0.0.0:8000`

### Step 2: Generate Test Data (10 seconds)
```bash
# In a NEW terminal:
python generate_test_data.py
```

Creates 5 test documents in `test_data/` folder

### Step 3: Run Tests (1 minute)
```bash
python test_comprehensive.py
```

---

## 🎯 What Gets Tested

✅ **10 Automated Tests:**
1. Health check
2. Root endpoint
3. Upload document #1
4. Upload document #2
5. List all documents
6. Chat - general question
7. Chat - document specific
8. Multiple chat questions
9. Get chat history
10. Delete document

---

## 📊 Expected Output

```
======================================================================
FASTAPI COMPREHENSIVE TESTING
======================================================================

[TEST 1] Health Check
✓ Status: 200
✓ Response: {'status': 'healthy'}

[TEST 2] Root Endpoint
✓ Message: Local AI Document Chat API

[TEST 3] Upload Text Document
✓ Document ID: doc_1
✓ Filename: test_document.txt
✓ Size: 523 bytes

... (more tests)

======================================================================
TEST SUMMARY
======================================================================
✓ All 10 tests passed!

Endpoints tested:
  ✓ GET  /
  ✓ GET  /health
  ✓ POST /upload
  ✓ GET  /documents
  ✓ POST /chat
  ✓ GET  /history
  ✓ DELETE /documents/{id}
```

---

## 🌐 Browser Testing (Alternative)

1. Start API: `python backend/main.py`
2. Open: http://localhost:8000/docs
3. Click any endpoint
4. Click "Try it out"
5. Fill parameters
6. Click "Execute"
7. See results!

---

## 📁 Test Files Created

```
test_data/
├── ai_overview.txt       (AI concepts)
├── python_guide.txt      (Python programming)
├── fastapi_tutorial.txt  (FastAPI guide)
├── ml_basics.txt         (Machine learning)
└── data_science.txt      (Data science)
```

---

## 🎓 What You're Testing

- ✅ FastAPI endpoints
- ✅ File upload
- ✅ Document storage
- ✅ Chat functionality
- ✅ CRUD operations
- ✅ Error handling
- ✅ API documentation

---

## 🐛 If Something Fails

**API won't start?**
```bash
pip install fastapi uvicorn python-multipart
```

**Tests fail?**
```bash
pip install requests
```

**Port in use?**
```python
# Edit backend/main.py, line 95:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

---

## ✨ Quick Commands

```bash
# Generate test data
python generate_test_data.py

# Upload all test files
python test_upload_all.py

# Run all tests
python test_comprehensive.py

# Quick health check
python test_api.py
```

---

**Ready? Just run these 3 commands:**

```bash
python backend/main.py          # Terminal 1
python generate_test_data.py    # Terminal 2
python test_comprehensive.py    # Terminal 2
```

🎉 Done! Your API is tested and working!
