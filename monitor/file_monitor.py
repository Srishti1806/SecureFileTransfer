"""
Main File Monitoring Logic
"""

from pathlib import Path

from logging_system.logger import logger
from logging_system.audit_logger import audit_logger
from utils.helpers import get_current_time, get_username
from integrity.hash_manager import HashManager
from integrity.integrity_checker import IntegrityChecker
from authorization.authorization_engine import AuthorizationEngine
from alerts.alert_manager import alert_manager
from dashboard.dashboard import dashboard


class FileMonitor:

    @staticmethod
    def process_event(event_type, source_path, destination_path=None):

        source = Path(source_path)

        filename = source.name

        timestamp = get_current_time()

        username = get_username()

        file_hash = ""

        # Generate hash if file exists
        if source.exists() and source.is_file():
            file_hash = HashManager.generate_sha256(source)

        # Log event
        logger.info(f"{event_type}: {filename}")

        # Authorization check
        auth_result = AuthorizationEngine.check_transfer(
            source,
            destination_path
        )

        # Integrity check
        integrity_passed = True

        if file_hash:
            result = IntegrityChecker.verify_integrity(
                source,
                file_hash
            )

            integrity_passed = (
                result["status"] == "PASSED"
            )

        # Alert generation
        severity = auth_result["severity"]
        reason = auth_result["reason"]

        if severity == "LOW":
            alert_manager.info(reason)

        elif severity == "MEDIUM":
            alert_manager.warning(reason)

        elif severity == "HIGH":
            alert_manager.high(reason)

        elif severity == "CRITICAL":
            alert_manager.critical(reason)

        # Audit logging
        audit_logger.log_event(
            timestamp=timestamp,
            username=username,
            event=event_type,
            filename=filename,
            source=str(source),
            destination=str(destination_path) if destination_path else "",
            file_hash=file_hash,
            authorization=auth_result["reason"],
            alert=auth_result["severity"]
        )

        # Update dashboard
        dashboard.update(
            event=event_type,
            authorized=auth_result["authorized"],
            integrity_passed=integrity_passed
        )

        dashboard.display()