"""
Upload All Test Data
Uploads all generated test documents to the API
"""

import requests
from pathlib import Path

BASE_URL = "http://localhost:8000"
test_dir = Path("test_data")

print("="*70)
print("UPLOADING TEST DATA TO API")
print("="*70)

# Check if test data exists
if not test_dir.exists():
    print("\n✗ Test data not found!")
    print("Run: python generate_test_data.py")
    exit(1)

# Get all text files
files = list(test_dir.glob("*.txt"))
print(f"\nFound {len(files)} files to upload\n")

uploaded = []

for file_path in files:
    print(f"Uploading: {file_path.name}...")
    
    try:
        with open(file_path, "rb") as f:
            response = requests.post(
                f"{BASE_URL}/upload",
                files={"file": (file_path.name, f, "text/plain")}
            )
        
        if response.status_code == 200:
            data = response.json()
            uploaded.append(data)
            print(f"  ✓ ID: {data['document_id']}")
            print(f"  ✓ Size: {data['size']} bytes")
        else:
            print(f"  ✗ Error: {response.status_code}")
    
    except Exception as e:
        print(f"  ✗ Error: {e}")

print("\n" + "="*70)
print("UPLOAD COMPLETE")
print("="*70)
print(f"\nUploaded: {len(uploaded)}/{len(files)} files")

if uploaded:
    print("\nDocument IDs:")
    for doc in uploaded:
        print(f"  - {doc['document_id']}: {doc['filename']}")
    
    print("\nNow you can:")
    print("  1. View docs: http://localhost:8000/docs")
    print("  2. List all: GET /documents")
    print("  3. Chat: POST /chat")
    print("  4. Run tests: python test_comprehensive.py")

print("="*70 + "\n")
