"""Sleep/wake/exit commands, called directly by core/state_machine.py."""


def go_to_sleep():
    """TODO: trigger TTS 'Going to sleep', hand control back to state machine."""
    raise NotImplementedError


def exit_program():
    """TODO: trigger TTS farewell, clean shutdown (close Playwright, etc.)."""
    raise NotImplementedError
