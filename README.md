# LinkScribe

AI-powered LinkedIn Post Generator built with FastAPI, Ollama (Gemma-2B), and a responsive frontend.


## Overview
LinkScribe helps professionals generate engaging LinkedIn posts automatically.  
Users can customize the 'topic, tone, audience, post length, and number of posts'.  
The backend uses 'Ollama LLM (Gemma-2B)' served via 'FastAPI + ngrok', while the frontend is built with HTML, CSS, and JavaScript.


## How to Use
1. Backend Setup
   - Install dependencies:
     ```bash
     pip install -r backend/requirements.txt
     ```
   - Start Ollama and pull the model:
     ```bash
     ollama serve
     ollama pull gemma:2b
     ```
   - Run the FastAPI server:
     ```bash
     cd backend
     python main.py
     ```
   - Copy the ngrok public URL from the terminal.

2. Frontend Setup
   - Open `frontend/index.html` in your browser.
   - In `script.js`, replace the `apiUrl` with your ngrok public URL:
     ```js
     const apiUrl = "https://<your-ngrok-id>.ngrok-free.app/generate_post";
     ```

3. Start generating posts 

##  Tech Stack
- Backend: FastAPI, Ollama (Gemma-2B), ngrok  
- Frontend: HTML, CSS, JavaScript  
- AI Model: Gemma-2B via Ollama  


