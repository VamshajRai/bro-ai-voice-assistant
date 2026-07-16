# Bro AI

A Python-based voice assistant with wake-word activation, local AI responses, live news, music playback, browser control, and a real-time animated web dashboard.

## Features

- **Wake-word activation** — say "hello bro" to start a conversation
- **Local AI responses** — general questions are answered by a locally-run LLM via [Ollama](https://ollama.com) (no API keys, no cost, works offline)
- **Live news** — fetches top India-related headlines via NewsAPI, with a domain-based fallback for reliability
- **Web & app control** — open/close Google, YouTube, LinkedIn, Facebook by voice
- **Music playback** — play songs from a local music library by voice command
- **Live web dashboard** — a real-time animated frontend (FastAPI + WebSockets) that visually reflects the assistant's state (idle / listening / speaking) as it happens

## Tech Stack

- **Backend / voice loop:** Python, `speech_recognition`, `pyttsx3`
- **AI:** [Ollama](https://ollama.com) running `llama3.2` locally
- **News:** [NewsAPI](https://newsapi.org)
- **Frontend server:** FastAPI + WebSockets
- **Frontend UI:** HTML, CSS, vanilla JavaScript

## Project Structure

```
bro-ai-voice-assistant/
├── main.py              # voice assistant loop (wake word, commands, TTS)
├── musiclibrary.py       # song name -> URL mapping
├── server.py             # FastAPI server bridging main.py to the frontend
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/bro-ai-voice-assistant.git
cd bro-ai-voice-assistant
```

### 2. Install dependencies
```bash
pip install speechrecognition pyttsx3 requests ollama fastapi uvicorn python-multipart pyaudio
```

### 3. Install Ollama and pull the model
Download Ollama from [ollama.com](https://ollama.com), then:
```bash
ollama pull llama3.2
```

### 4. Add your NewsAPI key
Get a free key from [newsapi.org](https://newsapi.org/register) and set it in `main.py`.

> It's recommended to move this into an environment variable rather than hardcoding it, especially before pushing to a public repo.

### 5. Run it

Open two terminals:

**Terminal 1 — start the dashboard server:**
```bash
uvicorn server:app --reload
```
Then open `http://localhost:8000` in your browser.

**Terminal 2 — start the voice assistant:**
```bash
python main.py
```

## Usage

- Say **"hello bro"** to wake it up
- Ask it anything — general questions, "play [song]", "open youtube", "close browser", "news"
- Say **"bye"**, **"stop"**, or **"exit"** to end the conversation

## Screenshots

![Bro AI Dashboard](screenshot/dashboard1.png)
![Bro AI Dashboard](screenshot/dashboard2.png)
![Bro AI Dashboard](screenshot/dashboard3.png)

## License

MIT