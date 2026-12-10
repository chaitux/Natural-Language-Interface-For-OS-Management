import re

NAME = r"[\w.-]+\.(txt|doc|pdf)"
FOLDER = r"%USERPROFILE%\\(Desktop|Documents|Downloads)"

# Only these command shapes may run; anything else is rejected
ALLOWED_COMMANDS = [
    r"dir",
    r"dir C:\\",
    r"dir C:\\Windows\\System32\\\*\.exe",
    r"ver",
    r"dir " + FOLDER,
    r"cd " + FOLDER,
    r"type nul > " + NAME,
    r"del " + NAME,
    r"move " + NAME + " " + FOLDER,
    r"C:\\Windows\\System32\\taskkill\.exe /IM (notepad|calc)\.exe /F",
]

def validate_command(command):
    if not command:
        return False
    return any(re.fullmatch(pattern, command, re.IGNORECASE) for pattern in ALLOWED_COMMANDS)
