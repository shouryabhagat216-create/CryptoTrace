print("=" * 40)
print("Blockchain Transaction Analyzer")
print("=" * 40)

print("1. Wallet Analyzer")
print("2. Transaction Analyzer")
print("3. Wallet Relationship")
print("4. Generate PDF Report")
print("5. Exit")

choice = input("\nSelect an option: ")

if choice == "1":
    import wallet_analyzer

elif choice == "2":
    import transaction_analyzer

elif choice == "3":
    import wallet_relationship

elif choice == "4":
    import reports.report_generator

else:
    print("Goodbye!")
