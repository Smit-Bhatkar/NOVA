"""
SLEEPING / ACTIVE state machine for the wake-word flow.

SLEEPING (default on startup):
    - Only the wake-word detector runs.
    - On hearing "NOVA" -> speak "Yes, I'm listening" -> switch to ACTIVE.

ACTIVE:
    - Full STT + parser/NLU pipeline runs on every utterance.
    - "go to sleep"        -> speak "Going to sleep" -> switch to SLEEPING.
    - "shut yourself" / "goodbye" -> speak farewell -> terminate program.
    - Everything else is treated as a normal command and sent to
      core/parser.py -> core/nlu.py -> core/dispatcher.py.
"""
from enum import Enum, auto


class State(Enum):
    SLEEPING = auto()
    ACTIVE = auto()


class NovaStateMachine:
    def __init__(self):
        self.state = State.SLEEPING

    def handle_wake_word(self):
        """TODO: transition SLEEPING -> ACTIVE, trigger TTS greeting."""
        raise NotImplementedError

    def handle_utterance(self, text: str):
        """
        TODO: only called while ACTIVE. Check for sleep/exit phrases first,
        otherwise hand off to the parser/NLU/dispatcher pipeline.
        """
        raise NotImplementedError
