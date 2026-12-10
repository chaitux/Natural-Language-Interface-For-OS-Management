import os
from datetime import datetime

# Keep the log next to this file so a cd does not move it
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "command_log.txt")

def log_command(command):
    try:
        with open(LOG_FILE, "a") as log_file:
            log_file.write(f"{datetime.now()} - {command}\n")
    except Exception as e:
        print(f"Error logging command: {str(e)}")