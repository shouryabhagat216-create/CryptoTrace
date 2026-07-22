print("=" * 50)
print("      Blockchain Transaction Analyzer")
print("=" * 50)

wallet_address = input("\nEnter Wallet Address: ").strip()

print("\nAnalyzing wallet...\n")

print(f"Wallet Address : {wallet_address}")
print(f"Wallet Length  : {len(wallet_address)}")

# Detect blockchain

if wallet_address.startswith("0x") and len(wallet_address) == 42:
    blockchain = "Ethereum"

elif (
    wallet_address.startswith("1")
    or wallet_address.startswith("3")
    or wallet_address.startswith("bc1")
):
    blockchain = "Bitcoin"

else:
    blockchain = "Unknown"

print(f"Blockchain     : {blockchain}")
print("=" * 50)
print("Analysis Completed")