"""
Deterministic router: takes an intent dict (from parser.py OR nlu.py -- it
doesn't care which) and calls the matching skill handler. No LLM calls
happen anywhere in this file.
"""

# TODO: populate as skills are implemented, e.g.:
# from skills import app_control, browser_control, youtube_control, spotify_control, system
#
# INTENT_HANDLERS = {
#     "app_open": app_control.open_app,
#     "browser_search": browser_control.search,
#     "youtube_search": youtube_control.search_and_select,
#     "media_control": spotify_control.media_control,
#     "system": system.handle,
# }
INTENT_HANDLERS = {}


def dispatch(intent: dict):
    """
    Look up intent["intent"] in INTENT_HANDLERS and call it with the rest of
    the intent dict as arguments. Raise/log clearly on an unknown intent
    rather than failing silently.
    """
    raise NotImplementedError
