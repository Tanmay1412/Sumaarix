import requests
from configs.settings import OLLAMA_MODEL, OLLAMA_BASE_URL

def get_llm():
    return OllamaClient()

class OllamaClient:
    def __init__(self):
        self.model = OLLAMA_MODEL
        self.base_url = OLLAMA_BASE_URL

    def invoke(self, prompt):
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "No response")
        except requests.exceptions.ConnectionError as e:
            return f"Error: Cannot connect to Ollama at {self.base_url}. Make sure Ollama is running."
        except requests.exceptions.Timeout:
            return f"Error: Request to Ollama timed out. Please try again."
        except Exception as e:
            return f"Error: {str(e)}"