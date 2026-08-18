"""
Speech-to-text wrapper. Engine choice (Vosk default, faster-whisper optional)
comes from config -- code calling this module shouldn't care which one is
active underneath.
"""


class SpeechToText:
    def __init__(self, config: dict):
        """TODO: init Vosk or faster-whisper based on config['stt_engine']."""
        raise NotImplementedError

    def listen_and_transcribe(self) -> str:
        """TODO: capture mic audio (sounddevice) and return transcribed text."""
        raise NotImplementedError
