"""
Loads config.yaml (per-teammate, gitignored) and exposes settings to the rest
of the app. Nothing in the codebase should hardcode a model name, STT engine,
or feature flag directly -- always read it from here.
"""
import yaml

DEFAULT_CONFIG_PATH = "config.yaml"


def load_config(path: str = DEFAULT_CONFIG_PATH) -> dict:
    """
    TODO: load and validate config.yaml, fall back to sane defaults for any
    missing keys (compare against config.yaml.example), and raise a clear
    error if config.yaml doesn't exist yet (remind user to copy from
    config.yaml.example).
    """
    raise NotImplementedError
