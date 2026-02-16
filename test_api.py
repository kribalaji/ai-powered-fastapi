"""
Quick Start Script
Run this to test the API
"""

import requests
import json

BASE_URL = "http://localhost:8000"

print("="*70)
print("LOCAL AI DOCUMENT CHAT - QUICK TEST")
print("="*70)

# Test 1: Health check
print("\n1. Testing health endpoint...")
try:
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.json()['status']}")
    print("   ✓ API is running!")
except Exception as e:
    print(f"   ✗ Error: {e}")
    print("\n   Make sure the API is running:")
    print("   python backend/main.py")
    exit(1)

# Test 2: List documents
print("\n2. Listing documents...")
response = requests.get(f"{BASE_URL}/documents")
docs = response.json()["documents"]
print(f"   Documents: {len(docs)}")

# Test 3: Chat
print("\n3. Testing chat...")
response = requests.post(
    f"{BASE_URL}/chat",
    json={"question": "Hello, how are you?"}
)
answer = response.json()["answer"]
print(f"   Answer: {answer[:100]}...")

print("\n" + "="*70)
print("✓ ALL TESTS PASSED!")
print("="*70)
print("\nAPI Documentation: http://localhost:8000/docs")
print("\nNext steps:")
print("  1. Install Ollama: https://ollama.ai/download")
print("  2. Pull a model: ollama pull llama3.2")
print("  3. We'll integrate it next!")
print("="*70 + "\n")
