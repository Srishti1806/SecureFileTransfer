"""
Global Configuration File
Secure File Transfer Monitoring System
"""

from pathlib import Path

# -------------------------------------------------
# BASE PATHS
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

MONITORED_FOLDER = BASE_DIR / "monitored_folder"

LOG_FOLDER = BASE_DIR / "logs"

REPORT_FOLDER = BASE_DIR / "reports_output"

SCREENSHOT_FOLDER = BASE_DIR / "screenshots"

TEST_FOLDER = BASE_DIR / "test_files"

# -------------------------------------------------
# HASH SETTINGS
# -------------------------------------------------

HASH_ALGORITHM = "sha256"

BUFFER_SIZE = 65536

# -------------------------------------------------
# LOGGING SETTINGS
# -------------------------------------------------

LOG_LEVEL = "INFO"

SECURITY_LOG = LOG_FOLDER / "security.log"

AUDIT_LOG = LOG_FOLDER / "audit_log.csv"

ALERT_LOG = LOG_FOLDER / "alerts.log"

# -------------------------------------------------
# REPORT SETTINGS
# -------------------------------------------------

REPORT_NAME = "Audit_Report"

GENERATE_DAILY_REPORT = True

GENERATE_SUMMARY = True

# -------------------------------------------------
# FILE SIZE LIMITS
# -------------------------------------------------

LARGE_FILE_SIZE_MB = 100

# -------------------------------------------------
# RAPID TRANSFER DETECTION
# -------------------------------------------------

MAX_FILES_PER_MINUTE = 50

# -------------------------------------------------
# USB DETECTION
# -------------------------------------------------

ENABLE_USB_DETECTION = True

# -------------------------------------------------
# CLOUD FOLDER NAMES
# -------------------------------------------------

CLOUD_FOLDERS = [
    "OneDrive",
    "Google Drive",
    "Dropbox",
    "iCloud"
]

# -------------------------------------------------
# NETWORK SHARE PREFIX
# -------------------------------------------------

NETWORK_PREFIX = "\\\\"

# -------------------------------------------------
# ALERT SEVERITY
# -------------------------------------------------

LOW = "LOW"

MEDIUM = "MEDIUM"

HIGH = "HIGH"

CRITICAL = "CRITICAL"