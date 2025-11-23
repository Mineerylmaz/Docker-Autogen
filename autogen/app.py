import os
import requests
import autogen  # artık burada hata almamamız lazım

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
MODEL_NAME = "llama3"

def ollama_chat(messages):
    url = f"{OLLAMA_BASE_URL}/api/chat"
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }
    resp = requests.post(url, json=payload)
    resp.raise_for_status()
    data = resp.json()
    return data["message"]["content"]

if __name__ == "__main__":
    print("✅ autogen import edildi, versiyon:", getattr(autogen, "__version__", "bilinmiyor"))

    try:
        answer = ollama_chat([
            {"role": "user", "content": "Merhaba, yerel modelden geliyorsun değil mi?"}
        ])
        print("✅ MODEL CEVABI:\n", answer)
    except Exception as e:
        print("❌ MODEL HATASI:", e)
