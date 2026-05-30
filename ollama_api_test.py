import requests
import json

url = "http://localhost:11434/api/generate"

payload = {
        "model": "llama3.2:latest",
    "prompt": "Explain Kubernetes in simple words",
    "stream": False
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.text)


