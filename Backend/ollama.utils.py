import requests
import time

OLLAMA_URL = "http://localhost:11434"


def is_ollama_running() -> bool:
    """Check if Ollama server is running."""
    try:
        requests.get(OLLAMA_URL)
        return True
    except requests.exceptions.ConnectionError:
        return False


def warmup_model(model_name: str = "gemma:2b", retries: int = 5, wait: int = 10) -> bool:
    """Warm up the LLM model with retries."""
    print(f"\n Warming up {model_name} model...")
    for i in range(retries):
        try:
            warmup_data = {
                "model": model_name,
                "prompt": "Quick test. Answer in one word.",
                "stream": False
            }
            response = requests.post(f"{OLLAMA_URL}/api/generate", json=warmup_data, timeout=180)
            if response.status_code == 200:
                print("Model is warmed up and ready!")
                return True
        except requests.exceptions.RequestException as e:
            print(f"Attempt {i+1}/{retries} failed. Retrying in {wait} seconds... Error: {e}")
        time.sleep(wait)
    return False


def create_prompt(topic: str, tone: str, audience: str, length: str, samples: int) -> str:
    """Generate a structured prompt for LinkedIn posts."""
    return f"""You are an expert social media strategist for LinkedIn.
    Generate {samples} sample posts.
    Topic: "{topic}"
    Tone: "{tone}"
    Audience: "{audience}"
    Length: "{length}"
    RULES: Each post should be clear, structured, end with a question, and include 3–5 hashtags.
    """
