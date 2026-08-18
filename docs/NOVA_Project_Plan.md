# NOVA — Offline Desktop Assistant

A JARVIS-inspired, fully offline, model-agnostic desktop assistant. Team of 5.

---

## 1. Core Philosophy

NOVA must work regardless of which Ollama model a teammate runs (e.g. `qwen2.5:3b`, `llama3.2`, `phi`, etc.), with **zero hardcoded model dependency** and **zero paid/limited APIs**. The way we achieve this:

> **The LLM is never allowed to directly control anything.** It only translates natural language into a structured intent. Everything after that is deterministic Python.

```
Voice/Text Input → parser.py (fast-path) → [match? use it] → [no match] → LLM NLU → Intent JSON → Dispatcher → Skill Modules → Action
```

This keeps NOVA's behavior consistent across weak/strong models and weak/strong hardware — the LLM's job is narrow (text → JSON), so even a small model like `qwen2.5:3b` can handle it reliably when given a strict schema + few-shot examples.

**`parser.py` — fast-path before the LLM:** A dedicated module tried first on every input, using regex/keyword pattern matching for common, predictable phrasing (e.g. `"open (notepad|chrome|file explorer)"`, `"pause|play|resume"`, `"go to sleep"`, `"shut yourself"`). If it finds a confident match, that intent is used directly and the LLM is skipped entirely — this avoids LLM inference latency (hundreds of ms to a couple seconds depending on hardware) for the most common commands, and means core functionality still works fast even on weak laptops. Only unmatched/ambiguous phrasing falls through to the LLM-based NLU layer.

### Example intent schema
```json
{"intent": "app_open", "app": "notepad"}
{"intent": "browser_search", "engine": "google", "query": "github"}
{"intent": "youtube_search", "query": "lofi beats", "select_result": 2}
{"intent": "media_control", "action": "pause"}
```

---

## 2. Tech Stack

| Component | Choice | Why |
|---|---|---|
| LLM runtime | Ollama (model set via per-user config, never hardcoded) | Fully offline, free, no limits, swappable per teammate |
| NLU | Ollama JSON-mode prompt + few-shot examples, with regex fallback parser | Model-agnostic, reliable even on small models |
| STT | Vosk (default), faster-whisper (optional, for stronger hardware) | Vosk is light enough for any laptop; faster-whisper as an opt-in upgrade |
| Wake word | openWakeWord | Fully open-source and offline (unlike Porcupine, which has usage limits) |
| TTS | pyttsx3 | Offline, lightweight, works on any spec |
| Browser/YouTube automation | Playwright with **persistent context** (dedicated NOVA Chrome profile) | CDP-based (not OS input simulation) so it isn't blocked by the WSL/Windows display boundary; persistent profile keeps GitHub/YouTube/LinkedIn logins after a one-time manual login |
| App opening (v1 scope: open-only, no typing) | Python `subprocess` (via WSL/Windows interop) | Launching a process isn't GUI automation, so it works cleanly from WSL with no boundary issues |
| Runtime environment | WSL/Ubuntu is fine | App-opening is subprocess-based, browser control is CDP-based — neither needs OS-level GUI automation, so the WSL↔Windows display boundary problem doesn't apply |
| Dispatcher | Plain Python dict mapping `intent → handler function` | No need for a message queue at this scale |
| Backend | Python | As required |

**Not in v1 (future scope):** typing directly into native apps like Notepad. If needed later, the practical path is invoking `powershell.exe` from WSL (interop allows this) to run `SendKeys`-based automation on the Windows side, since pure WSL-side `pyautogui` cannot reach native Windows windows.

---

## 3. Wake Word State Machine

NOVA runs one continuous audio pipeline with two states:

**SLEEPING (default on startup)**
- Only the wake-word detector (openWakeWord) is active, listening for "NOVA."
- Nothing else is transcribed or processed — saves compute, avoids false triggers.
- On hearing "NOVA" → say **"Yes, I'm listening"** → switch to ACTIVE.

**ACTIVE**
- Full STT pipeline runs continuously; every utterance goes through the NLU → dispatcher pipeline.
- Special phrases, checked before normal intent parsing:
  - **"Go to sleep"** → say **"Going to sleep"** → switch back to SLEEPING.
  - **"Shut yourself" / "Goodbye"** → say a farewell → terminate the program.
- All other speech is treated as a normal command (open app, search, playback control, etc.).

No need to repeat the wake word for every command — only to re-enter ACTIVE mode from SLEEPING.

---

## 4. Config (no hardcoded model, per-teammate)

Each teammate has their own `config.yaml` (or `.env`), e.g.:
```yaml
ollama_model: "qwen2.5:3b"
stt_engine: "vosk"      # or "faster-whisper"
tts_enabled: true
wake_word_enabled: true
spotify_premium: false  # enables Tier 2 (API search+play) if true
```
Code never references a specific model or engine name directly — always reads from this config.

---

## 5. Skill Modules (pluggable architecture)

Each skill is an isolated Python module registered with the dispatcher, so new skills can be added without touching core logic:
- `app_control` — open apps (Notepad, VS Code, Chrome, File Explorer, etc.) — open-only, subprocess launch
- `browser_control` — search, navigation (Playwright)
- `youtube_control` — search, select result, play/pause (Playwright)
- `spotify_control` — two-tier design:
  - **Tier 1 (always works, no auth):** basic media-key simulation for play/pause/next/prev — controls whatever's currently playing, no Spotify account requirements
  - **Tier 2 (bonus, Premium accounts only):** Spotify Web API with one-time OAuth login (same persistent-login pattern as the Chrome setup) for "search and play a specific track." Requires a free Spotify developer app registration. Remote playback control via the API only works on **Premium** accounts — free-tier accounts can search but can't be remote-controlled to start playback. Teammates without Premium simply fall back to Tier 1.
- `system` — sleep/wake/exit commands

---

## 6. Suggested Work Split (5 people)

1. **Audio pipeline** — STT integration, openWakeWord, mic handling, sleep/active state machine
2. **NLU/Intent layer** — Ollama prompt design, JSON schema validation, regex fallback parser
3. **Core dispatcher + skill framework** — plugin architecture, config loader, intent routing
4. **Skills: system & app control** — opening apps, `subprocess`/interop handling
5. **Skills: browser/YouTube automation (Playwright) + TTS + integration testing**

---

## 7. Open Items for Later Discussion
- Typing into native apps (Notepad, VS Code) beyond open-only
- Expanding skills (Spotify, file management, system settings, etc.)
- Packaging/distribution for teammates' machines
