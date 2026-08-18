"""
Fast-path rule-based intent parser, tried BEFORE the LLM on every input.

Goal: catch common, predictable phrasing instantly (no LLM latency) using
regex/keyword matching. Anything that doesn't confidently match here falls
through to core/nlu.py.

Must return intents in the exact same JSON shape that nlu.py produces, so
the dispatcher doesn't care which one handled a given input.
"""
import re

# TODO: flesh out patterns for each intent. Examples to start from:
#   r"open (notepad|chrome|vs ?code|file explorer|explorer)"  -> app_open
#   r"(pause|play|resume)"                                     -> media_control
#   r"go to sleep"                                              -> system (sleep)
#   r"shut yourself|goodbye"                                    -> system (exit)
PATTERNS = []


def try_parse(text: str) -> dict | None:
    """
    Attempt to match `text` against known patterns.
    Returns an intent dict on a confident match, or None if nothing matched
    (caller should then fall through to the LLM-based NLU).
    """
    raise NotImplementedError
