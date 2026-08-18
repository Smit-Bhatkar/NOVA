"""
NOVA entry point.

TODO (once modules above are implemented):
    1. Load config (core.config.load_config)
    2. Init audio.stt.SpeechToText, audio.tts.TextToSpeech,
       audio.wake_word.WakeWordDetector
    3. Init core.state_machine.NovaStateMachine
    4. Init skills that need setup (skills.browser_control.BrowserControl,
       skills.youtube_control.YouTubeControl) and register handlers in
       core.dispatcher.INTENT_HANDLERS
    5. Main loop:
       - while SLEEPING: wake_word.listen_for_wake_word()
       - while ACTIVE: stt.listen_and_transcribe() -> state_machine.handle_utterance()
"""


def main():
    raise NotImplementedError


if __name__ == "__main__":
    main()
