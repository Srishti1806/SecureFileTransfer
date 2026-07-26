from logging_system.logger import logger
from logging_system.audit_logger import audit_logger
from utils.helpers import get_username, get_current_time

logger.info("Monitoring Started")

logger.warning("Sensitive File Detected")

logger.error("Hash Verification Failed")

logger.critical("Unauthorized USB Transfer")

audit_logger.log_event(
    timestamp=get_current_time(),
    username=get_username(),
    event="COPY",
    filename="salary.xlsx",
    source=r"C:\Finance",
    destination=r"E:\USB",
    file_hash="ABC123DEF456",
    authorization="Denied",
    alert="Critical"
)

print("Logging Test Completed.")