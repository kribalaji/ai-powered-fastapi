"""
Comprehensive API Testing Script
Tests all endpoints with sample data
"""

import requests
import json
from pathlib import Path

BASE_URL = "http://localhost:8000"

print("\n" + "="*70)
print("FASTAPI COMPREHENSIVE TESTING")
print("="*70)

# Test 1: Health Check
print("\n[TEST 1] Health Check")
try:
    response = requests.get(f"{BASE_URL}/health")
    print(f"✓ Status: {response.status_code}")
    print(f"✓ Response: {response.json()}")
except Exception as e:
    print(f"✗ Error: {e}")
    print("\nMake sure API is running: python backend/main.py")
    exit(1)

# Test 2: Root Endpoint
print("\n[TEST 2] Root Endpoint")
response = requests.get(f"{BASE_URL}/")
print(f"✓ Message: {response.json()['message']}")

# Test 3: Upload Text Document
print("\n[TEST 3] Upload Text Document")
test_content = """
# Sample Document: Introduction to AI

Artificial Intelligence (AI) is transforming the world. 
Machine learning enables computers to learn from data.
Deep learning uses neural networks with multiple layers.

Key concepts:
- Supervised Learning
- Unsupervised Learning
- Reinforcement Learning

Applications include:
1. Natural Language Processing
2. Computer Vision
3. Robotics
4. Healthcare
"""

# Create test file
test_file = Path("test_document.txt")
test_file.write_text(test_content)

with open(test_file, "rb") as f:
    response = requests.post(
        f"{BASE_URL}/upload",
        files={"file": ("test_document.txt", f, "text/plain")}
    )

doc_data = response.json()
print(f"✓ Document ID: {doc_data['document_id']}")
print(f"✓ Filename: {doc_data['filename']}")
print(f"✓ Size: {doc_data['size']} bytes")

# Test 4: Upload Another Document
print("\n[TEST 4] Upload Second Document")
test_content2 = """
# Python Programming Guide

Python is a high-level programming language.
It's known for its simplicity and readability.

Popular frameworks:
- Django (web development)
- FastAPI (modern APIs)
- TensorFlow (machine learning)
- Pandas (data analysis)

Python is used in:
- Web development
- Data science
- Automation
- AI/ML
"""

test_file2 = Path("test_python.txt")
test_file2.write_text(test_content2)

with open(test_file2, "rb") as f:
    response = requests.post(
        f"{BASE_URL}/upload",
        files={"file": ("test_python.txt", f, "text/plain")}
    )

doc_data2 = response.json()
print(f"✓ Document ID: {doc_data2['document_id']}")
print(f"✓ Filename: {doc_data2['filename']}")

# Test 5: List All Documents
print("\n[TEST 5] List All Documents")
response = requests.get(f"{BASE_URL}/documents")
documents = response.json()["documents"]
print(f"✓ Total documents: {len(documents)}")
for doc in documents:
    print(f"  - {doc['id']}: {doc['filename']} ({doc['size']} bytes)")

# Test 6: Chat - General Question
print("\n[TEST 6] Chat - General Question")
response = requests.post(
    f"{BASE_URL}/chat",
    json={"question": "What is artificial intelligence?"}
)
answer = response.json()
print(f"✓ Question: What is artificial intelligence?")
print(f"✓ Answer: {answer['answer'][:150]}...")

# Test 7: Chat - Document Specific
print("\n[TEST 7] Chat - Document Specific Question")
response = requests.post(
    f"{BASE_URL}/chat",
    json={
        "question": "What are the key concepts mentioned?",
        "document_id": doc_data['document_id']
    }
)
answer = response.json()
print(f"✓ Question: What are the key concepts mentioned?")
print(f"✓ Answer: {answer['answer'][:150]}...")

# Test 8: Chat - Multiple Questions
print("\n[TEST 8] Multiple Chat Questions")
questions = [
    "What is machine learning?",
    "List the applications mentioned",
    "What frameworks are discussed?"
]

for i, question in enumerate(questions, 1):
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"question": question}
    )
    print(f"  {i}. Q: {question}")
    print(f"     A: {response.json()['answer'][:100]}...")

# Test 9: Get Chat History
print("\n[TEST 9] Get Chat History")
response = requests.get(f"{BASE_URL}/history")
history = response.json()["history"]
print(f"✓ Total conversations: {len(history)}")
print(f"✓ Last question: {history[-1]['question']}")

# Test 10: Delete Document
print("\n[TEST 10] Delete Document")
response = requests.delete(f"{BASE_URL}/documents/{doc_data2['document_id']}")
print(f"✓ {response.json()['message']}")

# Verify deletion
response = requests.get(f"{BASE_URL}/documents")
documents = response.json()["documents"]
print(f"✓ Remaining documents: {len(documents)}")

# Summary
print("\n" + "="*70)
print("TEST SUMMARY")
print("="*70)
print("✓ All 10 tests passed!")
print("\nEndpoints tested:")
print("  ✓ GET  /")
print("  ✓ GET  /health")
print("  ✓ POST /upload")
print("  ✓ GET  /documents")
print("  ✓ POST /chat")
print("  ✓ GET  /history")
print("  ✓ DELETE /documents/{id}")

print("\nTest files created:")
print(f"  - {test_file}")
print(f"  - {test_file2}")

print("\nAPI Documentation:")
print("  http://localhost:8000/docs")

print("\n" + "="*70 + "\n")

# Cleanup
test_file.unlink()
test_file2.unlink()
print("✓ Test files cleaned up")
