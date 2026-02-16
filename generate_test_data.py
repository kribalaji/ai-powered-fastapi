"""
Test Data Generator
Creates sample documents for testing
"""

from pathlib import Path

# Create test_data directory
test_dir = Path("test_data")
test_dir.mkdir(exist_ok=True)

print("="*70)
print("GENERATING TEST DATA")
print("="*70)

# Document 1: AI Overview
doc1 = """
# Artificial Intelligence: A Comprehensive Overview

## Introduction
Artificial Intelligence (AI) represents one of the most transformative technologies 
of the 21st century. It encompasses machine learning, deep learning, and neural networks.

## Key Concepts

### Machine Learning
Machine learning enables systems to learn from data without explicit programming.
Types include:
- Supervised Learning: Learning from labeled data
- Unsupervised Learning: Finding patterns in unlabeled data
- Reinforcement Learning: Learning through trial and error

### Deep Learning
Deep learning uses neural networks with multiple layers to process complex patterns.
Applications include image recognition, natural language processing, and speech synthesis.

## Applications
1. Healthcare: Disease diagnosis, drug discovery
2. Finance: Fraud detection, algorithmic trading
3. Transportation: Autonomous vehicles, route optimization
4. Entertainment: Recommendation systems, content generation

## Future Trends
- Explainable AI
- Edge AI
- Quantum Machine Learning
- AI Ethics and Governance

## Conclusion
AI continues to evolve rapidly, promising to revolutionize every industry.
"""

# Document 2: Python Programming
doc2 = """
# Python Programming: Complete Guide

## Why Python?
Python is a high-level, interpreted programming language known for:
- Simple and readable syntax
- Extensive standard library
- Large ecosystem of packages
- Cross-platform compatibility

## Core Concepts

### Data Types
- Numbers: int, float, complex
- Strings: text data
- Lists: ordered collections
- Dictionaries: key-value pairs
- Sets: unique elements

### Control Flow
- if/elif/else statements
- for loops
- while loops
- try/except error handling

## Popular Frameworks

### Web Development
- Django: Full-featured web framework
- FastAPI: Modern, fast API framework
- Flask: Lightweight web framework

### Data Science
- Pandas: Data manipulation
- NumPy: Numerical computing
- Matplotlib: Data visualization
- Scikit-learn: Machine learning

### AI/ML
- TensorFlow: Deep learning
- PyTorch: Neural networks
- Keras: High-level neural networks API

## Best Practices
1. Follow PEP 8 style guide
2. Write docstrings
3. Use virtual environments
4. Write unit tests
5. Use type hints

## Career Opportunities
Python developers are in high demand with average salaries of $100k-150k.
"""

# Document 3: FastAPI Tutorial
doc3 = """
# FastAPI: Modern Python Web Framework

## What is FastAPI?
FastAPI is a modern, fast web framework for building APIs with Python 3.7+.
It's based on standard Python type hints.

## Key Features
- Fast: Very high performance, on par with NodeJS and Go
- Fast to code: Increase development speed by 200-300%
- Fewer bugs: Reduce human errors by 40%
- Intuitive: Great editor support with auto-completion
- Easy: Designed to be easy to use and learn
- Short: Minimize code duplication
- Robust: Production-ready code with automatic documentation

## Basic Example
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}
```

## Advanced Features
- Automatic API documentation (Swagger UI)
- Data validation with Pydantic
- Dependency injection
- Security and authentication
- Background tasks
- WebSocket support

## Use Cases
1. RESTful APIs
2. Microservices
3. Real-time applications
4. Machine learning model serving
5. IoT backends

## Comparison with Other Frameworks
- Faster than Flask
- More modern than Django
- Better type safety than Express.js
- Easier than Spring Boot

## Deployment
FastAPI apps can be deployed to:
- Docker containers
- AWS Lambda
- Google Cloud Run
- Heroku
- DigitalOcean

## Learning Resources
- Official documentation: fastapi.tiangolo.com
- GitHub: github.com/tiangolo/fastapi
- Community: FastAPI Discord server
"""

# Document 4: Machine Learning Basics
doc4 = """
# Machine Learning Fundamentals

## What is Machine Learning?
Machine learning is a subset of AI that enables systems to learn and improve 
from experience without being explicitly programmed.

## Types of Machine Learning

### 1. Supervised Learning
Learning from labeled training data.
Examples:
- Classification: Email spam detection
- Regression: House price prediction

### 2. Unsupervised Learning
Finding patterns in unlabeled data.
Examples:
- Clustering: Customer segmentation
- Dimensionality reduction: Feature extraction

### 3. Reinforcement Learning
Learning through interaction with environment.
Examples:
- Game playing (AlphaGo)
- Robotics control
- Autonomous driving

## Common Algorithms

### Classification
- Logistic Regression
- Decision Trees
- Random Forest
- Support Vector Machines
- Neural Networks

### Regression
- Linear Regression
- Polynomial Regression
- Ridge/Lasso Regression

### Clustering
- K-Means
- DBSCAN
- Hierarchical Clustering

## Model Evaluation
- Accuracy, Precision, Recall
- F1 Score
- ROC-AUC
- Cross-validation
- Confusion Matrix

## Tools and Libraries
- Scikit-learn: General ML
- TensorFlow: Deep learning
- PyTorch: Research and production
- XGBoost: Gradient boosting
- Keras: High-level neural networks

## Best Practices
1. Start with simple models
2. Feature engineering is crucial
3. Always validate on unseen data
4. Monitor for overfitting
5. Document your experiments

## Career Path
ML Engineers earn $120k-200k with strong demand across industries.
"""

# Document 5: Data Science Guide
doc5 = """
# Data Science: Complete Roadmap

## What is Data Science?
Data science combines statistics, programming, and domain expertise to 
extract insights from data.

## Core Skills

### Programming
- Python (primary)
- R (statistics)
- SQL (databases)
- Git (version control)

### Mathematics
- Statistics and probability
- Linear algebra
- Calculus
- Optimization

### Tools
- Jupyter Notebooks
- Pandas (data manipulation)
- NumPy (numerical computing)
- Matplotlib/Seaborn (visualization)

## Data Science Workflow

### 1. Problem Definition
Understand business objectives and define success metrics.

### 2. Data Collection
Gather data from various sources:
- Databases
- APIs
- Web scraping
- Sensors/IoT

### 3. Data Cleaning
Handle missing values, outliers, and inconsistencies.

### 4. Exploratory Data Analysis (EDA)
Visualize and understand data patterns.

### 5. Feature Engineering
Create meaningful features for modeling.

### 6. Model Building
Select and train appropriate models.

### 7. Model Evaluation
Assess performance using relevant metrics.

### 8. Deployment
Put models into production.

### 9. Monitoring
Track model performance over time.

## Industry Applications

### Healthcare
- Disease prediction
- Drug discovery
- Patient monitoring

### Finance
- Risk assessment
- Fraud detection
- Algorithmic trading

### Retail
- Demand forecasting
- Customer segmentation
- Recommendation systems

### Technology
- Search engines
- Social media algorithms
- Ad targeting

## Career Opportunities
- Data Analyst: $70k-100k
- Data Scientist: $100k-150k
- ML Engineer: $120k-180k
- Data Engineer: $110k-160k

## Learning Path
1. Learn Python basics
2. Master Pandas and NumPy
3. Study statistics
4. Practice with real datasets
5. Build portfolio projects
6. Contribute to open source
"""

# Save all documents
documents = {
    "ai_overview.txt": doc1,
    "python_guide.txt": doc2,
    "fastapi_tutorial.txt": doc3,
    "ml_basics.txt": doc4,
    "data_science.txt": doc5
}

for filename, content in documents.items():
    filepath = test_dir / filename
    filepath.write_text(content)
    print(f"✓ Created: {filepath} ({len(content)} chars)")

print("\n" + "="*70)
print("TEST DATA GENERATED")
print("="*70)
print(f"\nLocation: {test_dir.absolute()}")
print(f"Files: {len(documents)}")
print("\nYou can now upload these files to test the API!")
print("\nUsage:")
print("  1. Start API: python backend/main.py")
print("  2. Upload files via: http://localhost:8000/docs")
print("  3. Or use: python test_upload_all.py")
print("="*70 + "\n")
