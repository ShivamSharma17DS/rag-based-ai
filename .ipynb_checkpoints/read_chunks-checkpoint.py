import requests

r = requests.post("http://localhost:11434/api/embed", json={
    "model": "bge-m3",
    "prompt": "Hello Ollama, how are you?"
})

embedding = r.json()["embedding"]
print(embedding)[0:5]