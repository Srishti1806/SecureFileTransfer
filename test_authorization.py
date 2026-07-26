from authorization.authorization_engine import AuthorizationEngine

tests = [

    (
        r"monitored_folder\notes.txt",
        None
    ),

    (
        r"monitored_folder\Finance\salary.xlsx",
        None
    ),

    (
        r"monitored_folder\Finance\salary.xlsx",
        r"usb_simulation\salary.xlsx"
    ),

    (
        r"monitored_folder\report.pdf",
        r"OneDrive\report.pdf"
    ),

    (
        r"monitored_folder\data.db",
        r"\\SERVER\Shared\data.db"
    )
]

print("=" * 60)
print("Authorization Engine Test")
print("=" * 60)

for source, destination in tests:

    result = AuthorizationEngine.check_transfer(
        source,
        destination
    )

    print("\nSource:", source)
    print("Destination:", destination)
    print(result)