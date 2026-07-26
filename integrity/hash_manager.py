"""
SHA-256 Hash Manager
"""

import hashlib
from pathlib import Path

from config import BUFFER_SIZE


class HashManager:
    """
    Generates cryptographic hashes for files.
    """

    @staticmethod
    def generate_sha256(file_path):
        """
        Generate SHA-256 hash for a file.
        """

        path = Path(file_path)

        if not path.exists():

            return None

        sha256 = hashlib.sha256()

        with open(path, "rb") as file:

            while True:

                data = file.read(BUFFER_SIZE)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    @staticmethod
    def compare_hash(original_hash, current_hash):
        """
        Compare two hashes.
        """

        return original_hash == current_hash