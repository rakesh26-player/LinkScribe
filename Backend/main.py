import requests
import uvicorn
import nest_asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pyngrok import ngrok

from ollama_utils import is_ollama_running, warmup_model, create_prompt

# --- Step 1: Check Ollama server ---
if not is_ollama_running():
    raise RuntimeError("Ollama server not running. Start it with: `ollama serve`")

# --- Step 2: Warmup model ---
if not warmup_model("gemma:2b"):
    raise RuntimeError("Failed to warm up model. Please restart and try again.")

# --- Step 3: Define FastAPI app ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PostRequest(BaseModel):
    topic: str
    tone: str
    length: str
    audience: str
    samples: int


@app.post("/generate_post")
async def generate_post(req: PostRequest):
    """Generate LinkedIn posts using Ollama."""
    full_prompt = create_prompt(req.topic, req.tone, req.audience, req.length, req.samples)

    ollama_data = {"model": "gemma:2b", "prompt": full_prompt, "stream": False}
    response = requests.post("http://localhost:11434/api/generate", json=ollama_data)
    response.raise_for_status()

    return {"post": response.json().get("response", "Error: No content generated.")}


# --- Step 4: Run with ngrok ---
if __name__ == "__main__":
    nest_asyncio.apply()

    #  Replace with your token
    NGROK_AUTHTOKEN = "YOUR_NGROK_AUTHTOKEN"
    ngrok.set_auth_token(NGROK_AUTHTOKEN)

    public_url = ngrok.connect(8000)
    print(f"Public URL: {public_url}")

    uvicorn.run(app, host="0.0.0.0", port=8000)
