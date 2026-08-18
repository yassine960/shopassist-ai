from ollama import Client
from config import OLLAMA_HOST

client = Client(host=OLLAMA_HOST)

response = client.chat(
    model="qwen2.5:7b-instruct",
    messages=[
        {
            "role": "user",
            "content": "Réponds simplement : Bonjour, la connexion fonctionne."
        }
    ],
)

print(response["message"]["content"])