"""
Sensitive File Configuration
"""

from pathlib import Path

# Folder names considered sensitive
SENSITIVE_FOLDERS = {
    "Finance",
    "HR",
    "Legal",
    "Projects",
    "Passwords",
    "Confidential"
}

# File extensions considered sensitive
SENSITIVE_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".xlsx",
    ".xls",
    ".csv",
    ".db",
    ".sql",
    ".bak",
    ".zip"
}


def is_sensitive_file(file_path):
    """
    Check whether a file belongs to a sensitive folder
    or has a sensitive extension.
    """

    path = Path(file_path)

    if path.suffix.lower() in SENSITIVE_EXTENSIONS:
        return True

    for part in path.parts:
        if part in SENSITIVE_FOLDERS:
            return True

    return False