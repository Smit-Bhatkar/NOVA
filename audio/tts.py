"""Text-to-speech wrapper using pyttsx3 (offline)."""


class TextToSpeech:
    def __init__(self, config: dict):
        """TODO: init pyttsx3 engine, only if config['tts_enabled'] is True."""
        raise NotImplementedError

    def say(self, text: str):
        """TODO: speak `text` aloud."""
        raise NotImplementedError
