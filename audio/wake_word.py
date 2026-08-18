"""Wake-word detection using openWakeWord, listens continuously for "NOVA"."""


class WakeWordDetector:
    def __init__(self, config: dict):
        """TODO: load model from config['wake_word_model']."""
        raise NotImplementedError

    def listen_for_wake_word(self) -> bool:
        """TODO: blocking/streaming listen, return True when "NOVA" is heard."""
        raise NotImplementedError
