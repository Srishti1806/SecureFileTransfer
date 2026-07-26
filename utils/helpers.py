"""
Utility Helper Functions
"""

import getpass
import os
from datetime import datetime


def get_current_time():
    """
    Returns current timestamp.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_username():
    """
    Returns current logged in user.
    """
    return getpass.getuser()


def format_file_size(size_bytes):
    """
    Converts bytes to readable format.
    """

    if size_bytes < 1024:
        return f"{size_bytes} Bytes"

    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} KB"

    elif size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.2f} MB"

    return f"{size_bytes / (1024 ** 3):.2f} GB"


def file_exists(path):
    """
    Checks whether file exists.
    """

    return os.path.exists(path)


def create_directory(path):
    """
    Creates directory if not existing.
    """

    os.makedirs(path, exist_ok=True)