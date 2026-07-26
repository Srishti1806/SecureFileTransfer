from alerts.alert_manager import alert_manager

print("=" * 60)
print("Alert Manager Test")
print("=" * 60)

alert_manager.info("Monitoring Started")

alert_manager.warning(
    "Sensitive File Detected"
)

alert_manager.high(
    "Large File Transfer"
)

alert_manager.critical(
    "Unauthorized USB Transfer"
)

print("\nAlert Test Completed")