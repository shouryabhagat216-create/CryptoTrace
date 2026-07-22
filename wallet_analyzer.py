import requests

print("=" * 50)
print("      Bitcoin Wallet Analyzer")
print("=" * 50)

wallet = input("\nEnter Bitcoin Wallet Address: ").strip()

url = f"https://blockstream.info/api/address/{wallet}"

response = requests.get(url)

if response.status_code == 200:

    data = response.json()

    chain_stats = data["chain_stats"]

    funded = chain_stats["funded_txo_sum"]
    spent = chain_stats["spent_txo_sum"]
    tx_count = chain_stats["tx_count"]

    balance = funded - spent

    print("\n========== WALLET REPORT ==========")
    print(f"Wallet Address : {wallet}")
    print(f"Transactions   : {tx_count}")
    print(f"Funded         : {funded} Satoshis")
    print(f"Spent          : {spent} Satoshis")
    print(f"Balance        : {balance} Satoshis")
    print("=" * 50)
    print("Analysis Completed Successfully!")

else:

    print("\nInvalid Wallet Address")