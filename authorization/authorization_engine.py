"""
Authorization Engine
"""

from pathlib import Path

from authorization.sensitive_files import is_sensitive_file
from config import (
    CLOUD_FOLDERS,
    NETWORK_PREFIX,
    LARGE_FILE_SIZE_MB,
    LOW,
    MEDIUM,
    HIGH,
    CRITICAL
)


class AuthorizationEngine:
    """
    Determines whether a file transfer is suspicious.
    """

    @staticmethod
    def check_transfer(source, destination=None):

        source_path = Path(source)

        result = {
            "authorized": True,
            "severity": LOW,
            "reason": "Normal Activity"
        }

        # Sensitive file check
        if is_sensitive_file(source_path):

            result["severity"] = HIGH
            result["reason"] = "Sensitive File Detected"

        # Destination checks
        if destination:

            destination = str(destination)

            # Network share
            if destination.startswith(NETWORK_PREFIX):

                result["authorized"] = False
                result["severity"] = CRITICAL
                result["reason"] = "Transferred to Network Share"

            # Cloud folder
            for folder in CLOUD_FOLDERS:

                if folder.lower() in destination.lower():

                    result["authorized"] = False
                    result["severity"] = HIGH
                    result["reason"] = f"Transferred to {folder}"

            # USB Simulation
            if "usb" in destination.lower():

                result["authorized"] = False
                result["severity"] = CRITICAL
                result["reason"] = "Sensitive File Copied to USB"

        # Large file detection
        try:

            if source_path.exists():

                size_mb = source_path.stat().st_size / (1024 * 1024)

                if size_mb >= LARGE_FILE_SIZE_MB:

                    result["severity"] = MEDIUM
                    result["reason"] = "Large File Transfer"

        except Exception:
            pass

        return result