"""YouTube search, result selection, and playback control via Playwright."""


class YouTubeControl:
    def __init__(self, browser_control):
        """TODO: reuse the same persistent Playwright context as browser_control
        rather than opening a second one."""
        raise NotImplementedError

    def search_and_select(self, query: str, select_result: int = 1):
        """TODO: navigate to youtube.com, search `query`, click the Nth result."""
        raise NotImplementedError

    def play_pause(self):
        """TODO: click the player's play/pause button or send spacebar to it."""
        raise NotImplementedError
