"""
Integrity Checker
"""

from integrity.hash_manager import HashManager
from logging_system.logger import logger


class IntegrityChecker:
    """
    Performs file integrity verification.
    """

    @staticmethod
    def verify_integrity(file_path, original_hash):

        current_hash = HashManager.generate_sha256(file_path)

        if current_hash is None:

            logger.error("File not found during integrity check.")

            return {
                "status": "FILE_NOT_FOUND",
                "hash": None
            }

        if HashManager.compare_hash(original_hash, current_hash):

            logger.info("Integrity Check PASSED")

            return {
                "status": "PASSED",
                "hash": current_hash
            }

        logger.warning("Integrity Check FAILED")

        return {
            "status": "FAILED",
            "hash": current_hash
        }