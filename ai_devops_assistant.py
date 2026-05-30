import requests
import json

url = "http://localhost:11434/api/generate"

payload ={
        "model": "llama3.2:latest",
        "prompt": "explain docker in short",
        "stream": False
        }


response = requests.post(url, json=payload)
result = response.json()
print(response.status_code)
print(response.text)
print(result["response"])


