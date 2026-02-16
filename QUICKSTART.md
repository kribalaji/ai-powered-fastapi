# 🚀 QUICK START - 5 Minutes to Running!

## ✅ Step 1: Install Dependencies (2 min)

```bash
cd C:\Users\user\Downloads\ai-powered-fastapi-app
pip install fastapi uvicorn python-multipart
```

## ✅ Step 2: Run the API (30 seconds)

```bash
python backend/main.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## ✅ Step 3: Test It! (1 min)

**Option A: Browser**
Open: http://localhost:8000/docs

**Option B: Test Script**
```bash
# In a new terminal:
python test_api.py
```

## 🎉 SUCCESS!

You now have a working FastAPI application!

---

## 📚 What's Next?

### Phase 2: Add Local AI (Ollama)

1. **Install Ollama**
   - Download: https://ollama.ai/download
   - Or: `winget install Ollama.Ollama`

2. **Pull AI Model**
   ```bash
   ollama pull llama3.2
   ```

3. **We'll integrate it** - I'll add the code!

---

## 🎯 Current Features

✅ FastAPI backend running
✅ File upload endpoint
✅ Chat endpoint (placeholder)
✅ Document management
✅ API documentation (auto-generated)

## 🔄 Coming Next

- [ ] Ollama integration (local AI)
- [ ] PDF/DOCX processing
- [ ] Vector database (ChromaDB)
- [ ] RAG system
- [ ] React frontend

---

## 💡 Quick Commands

```bash
# Run API
python backend/main.py

# Test API
python test_api.py

# View docs
# Open: http://localhost:8000/docs

# Stop API
# Press Ctrl+C
```

---

## 🐛 Troubleshooting

**Port already in use?**
```python
# Edit backend/main.py, change port:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

**Import errors?**
```bash
pip install fastapi uvicorn python-multipart --upgrade
```

---

## 🎓 What You Just Learned

✅ FastAPI basics
✅ REST API design
✅ File uploads
✅ API documentation
✅ Async Python

**Time spent**: 5 minutes
**Skills gained**: Production-ready API framework

---

Ready to add AI? Let me know and I'll add Ollama integration! 🚀
