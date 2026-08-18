"""
Browser search/navigation via Playwright, using a persistent context so
GitHub/YouTube/LinkedIn logins carry over between runs (see config.yaml's
playwright_user_data_dir).
"""


class BrowserControl:
    def __init__(self, config: dict):
        """TODO: launch Playwright with launch_persistent_context() pointed
        at config['playwright_user_data_dir']."""
        raise NotImplementedError

    def search(self, engine: str, query: str):
        """TODO: navigate to `engine`, fill search box, submit."""
        raise NotImplementedError
