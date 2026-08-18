"""
Open-only app control for v1 (no typing into apps yet -- see docs/NOVA_Project_Plan.md
"Open Items" section for the future typing approach via PowerShell SendKeys).

Works via subprocess, which is fine from WSL via Windows interop since
launching a process isn't GUI automation.
"""
import subprocess

# TODO: map friendly names to actual executables, e.g.:
# APP_COMMANDS = {
#     "notepad": ["notepad.exe"],
#     "vs code": ["code.exe"],
#     "chrome": ["chrome.exe"],
#     "file explorer": ["explorer.exe"],
# }
APP_COMMANDS = {}


def open_app(app: str):
    """TODO: look up `app` in APP_COMMANDS and subprocess.Popen it."""
    raise NotImplementedError
