# AI DevOps Assistant using Ollama and Python

## Project Overview

AI DevOps Assistant is a simple Generative AI project that uses a locally running Large Language Model (LLM) through Ollama and Python.

The assistant accepts DevOps-related questions and provides AI-generated responses without relying on cloud-based AI services.

This project demonstrates how DevOps Engineers can integrate Generative AI into automation workflows.

---

## Technologies Used

- Python 3
- Ollama
- Llama 3.2
- REST API
- Linux (Ubuntu)
- VS Code

---

## Project Architecture

User Question
      |
      v
Python Application
      |
      v
Ollama REST API
      |
      v
Llama 3.2 Model
      |
      v
AI Generated Response

---

## Features

- Run LLM locally
- No OpenAI API cost
- Python integration with AI
- REST API communication
- DevOps knowledge assistant
- Fast local inference

---

## Project Structure

ai-devops-assistant-ollama/

├── ai_devops_assistant.py

├── requirements.txt

├── README.md

└── screenshots/

---

## Prerequisites

Install Python

```bash
python3 --version
```

Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify installation

```bash
ollama --version
```

---

## Download Model

```bash
ollama pull llama3.2
```

Verify model

```bash
ollama list
```

---

## Start Ollama Service

```bash
ollama serve
```

Check API

```bash
curl http://localhost:11434
```

---

## Install Python Dependencies

```bash
pip install requests
```

or

```bash
pip install -r requirements.txt
```

---

## Python Code Example

```python
import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3.2:latest",
    "prompt": "Explain Docker in short",
    "stream": False
}

response = requests.post(url, json=payload)

print(response.status_code)

data = response.json()

print(data["response"])
```

---

## Run Project

```bash
python3 ai_devops_assistant.py
```

---

## Sample Output

Question:

```text
Explain Docker in short
```

Response:

```text
Docker is a containerization platform that allows developers to package,
ship, and run applications consistently across environments.
```

---

## Learning Outcomes

Through this project I learned:

- Generative AI fundamentals
- Large Language Models (LLMs)
- Ollama
- Local AI deployment
- REST APIs
- Python API integration
- Prompt Engineering basics
- AI for DevOps

---

## Future Enhancements

- AI Log Analyzer
- Kubernetes Troubleshooting Assistant
- Terraform Code Generator
- Jenkins Pipeline Generator
- DevOps Chatbot
- RAG-based Knowledge Assistant

---

## Author

Vishesh Pachauri

DevOps Engineer | AWS | Docker | Kubernetes | Terraform | Jenkins | Python | Generative AI
