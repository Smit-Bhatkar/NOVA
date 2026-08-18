# NOVA

An offline, model-agnostic desktop assistant. JARVIS-inspired — listens for commands, figures out intent, and acts on your PC (opens apps, controls the browser, YouTube, Spotify).

Full design rationale and architecture: [`docs/NOVA_Project_Plan.md`](docs/NOVA_Project_Plan.md)

## Design principles
- **No hardcoded model.** Every teammate runs their own Ollama model, set in their own `config.yaml`.
- **LLM never controls anything directly.** It only turns speech/text into a structured intent (JSON). A separate deterministic dispatcher does the actual work.
- **Fast-path first.** `core/parser.py` (regex/keyword matching) is tried before the LLM, so common commands don't wait on inference.
- **Fully offline core, free, no API limits.** Browser/YouTube/Spotify skills inherently need internet since those services do — that's expected and separate from the offline LLM requirement.

## Project structure
```
NOVA/
├── main.py                  # entry point
├── config.yaml.example      # copy to config.yaml and fill in your own values
├── .env.example              # copy to .env (only needed for Spotify Tier 2)
├── core/
│   ├── config.py             # loads config.yaml
│   ├── parser.py              # fast-path rule-based intent matcher
│   ├── nlu.py                  # LLM-based intent extraction (Ollama)
│   ├── dispatcher.py            # routes intents to skill handlers
│   └── state_machine.py          # SLEEPING / ACTIVE wake-word state machine
├── audio/
│   ├── stt.py                 # speech-to-text (Vosk / faster-whisper)
│   ├── tts.py                  # text-to-speech (pyttsx3)
│   └── wake_word.py             # wake word detection (openWakeWord)
├── skills/
│   ├── app_control.py         # open Notepad/VS Code/Chrome/File Explorer (open-only)
│   ├── browser_control.py      # Playwright, persistent login profile
│   ├── youtube_control.py       # search, select result, play/pause
│   ├── spotify_control.py        # Tier 1: media keys, Tier 2: API search+play (Premium)
│   └── system.py                  # sleep/wake/exit
├── models/                  # STT/wake-word model binaries go here (gitignored)
├── tests/
└── docs/
    └── NOVA_Project_Plan.md  # full architecture writeup
```

## Setup

1. **Install [Ollama](https://ollama.com)** and pull whichever model you want to use, e.g.:
   ```
   ollama pull qwen2.5:3b
   ```

2. **Clone and install dependencies:**
   ```
   git clone <repo-url>
   cd NOVA
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   playwright install chromium
   ```

3. **Set up your config:**
   ```
   cp config.yaml.example config.yaml
   ```
   Edit `config.yaml` with your model name, STT engine choice, and feature flags. This file is gitignored — never commit it.

4. **Download model files into `models/`:**
   - A [Vosk model](https://alphacephei.com/vosk/models) (small English model recommended for most laptops)
   - An openWakeWord model for the "NOVA" wake word (custom-trained — see `audio/wake_word.py` once implemented)

5. **(Optional) Spotify Tier 2 setup** — only if you have Premium and want "play [song name]" support:
   - Register a free app at the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - `cp .env.example .env` and fill in your client ID/secret
   - Set `spotify_premium: true` in `config.yaml`

6. **Run:**
   ```
   python main.py
   ```

## How it works (quick version)
NOVA starts in **SLEEPING** mode, only listening for the wake word. Say **"NOVA"** and it switches to **ACTIVE**, processing everything you say. Say **"go to sleep"** to go back to SLEEPING, or **"shut yourself" / "goodbye"** to exit. Full state machine details in the docs.

## Contributing
- One feature/skill per branch, PR into `main`.
- Keep the LLM out of anything that doesn't strictly need it — if a command can be handled deterministically (parser.py or a skill), don't route it through the model.
- New skills go in `skills/`, get registered in `core/dispatcher.py`'s `INTENT_HANDLERS`.

## Team
See `docs/NOVA_Project_Plan.md` for the current role split.
