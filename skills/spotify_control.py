"""
Two-tier Spotify control:

Tier 1 (always available, no auth): OS media-key simulation via the
`keyboard` library. Controls whatever's currently playing (Spotify, browser
audio, etc.) -- no account requirements.

Tier 2 (config['spotify_premium'] == True only): Spotify Web API via
spotipy, one-time OAuth login (credentials in .env, never committed), lets
you search + start playback of a specific track. Remote playback control
is a Premium-only restriction on Spotify's side, not something we can
work around for free accounts.
"""


def media_control(action: str):
    """TODO: Tier 1. action is one of play/pause/next/previous -- simulate
    the corresponding media key."""
    raise NotImplementedError


def search_and_play(query: str):
    """TODO: Tier 2 only. Search via spotipy, start playback on the active
    device. Should check config['spotify_premium'] before attempting this
    and fall back to a spoken message if False."""
    raise NotImplementedError
