"""
LLM-based intent extraction via Ollama, used only when core/parser.py has no
confident match. The model name is read from config, never hardcoded, so
this must work reasonably well across whatever model each teammate runs.

Uses Ollama's JSON mode + a strict system prompt + few-shot examples so
smaller models (e.g. qwen2.5:3b) stay reliable. If the model's output fails
to parse as valid JSON, retry once, then fall back to a clarifying
response instead of guessing.
"""

# TODO: define the system prompt + few-shot examples here (keep them here,
# not scattered elsewhere, since prompt tuning will be iterative).
SYSTEM_PROMPT = """..."""


def extract_intent(text: str, model: str) -> dict:
    """
    Call Ollama with `model`, ask for structured JSON intent output matching
    the schema documented in docs/NOVA_Project_Plan.md, parse and validate
    the response, and return the intent dict.
    """
    raise NotImplementedError
