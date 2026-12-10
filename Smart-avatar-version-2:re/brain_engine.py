import json
import urllib.request

def ask_ollama(prompt: str, model: str = "qwen3:1.7b", num_ctx: int = 1024) -> str:
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_ctx": num_ctx
        }
    }
    
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode("utf-8"))
        return data.get("response", "").strip()

if __name__ == "__main__":
    reply = ask_ollama("Give me three bullet points on how solar panels work.")
    print(reply)
