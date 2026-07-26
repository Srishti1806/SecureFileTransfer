from integrity.hash_manager import HashManager
from integrity.integrity_checker import IntegrityChecker

TEST_FILE = "monitored_folder/sample.txt"

print("=" * 50)
print("Secure File Transfer Monitoring System")
print("Integrity Test")
print("=" * 50)

original_hash = HashManager.generate_sha256(TEST_FILE)

print("\nOriginal SHA256:")
print(original_hash)

result = IntegrityChecker.verify_integrity(
    TEST_FILE,
    original_hash
)

print("\nVerification Result")
print(result)