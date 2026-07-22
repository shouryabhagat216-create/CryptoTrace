import requests

tx_hash = input("Enter Transaction Hash: ")

url = f"https://blockstream.info/api/tx/{tx_hash}"

response = requests.get(url)

if response.status_code == 200:

    tx = response.json()

    print("\n========== TRANSACTION REPORT ==========\n")

    print("Transaction ID :", tx["txid"])
    print("Version        :", tx["version"])
    print("Locktime       :", tx["locktime"])
    print("Size           :", tx["size"], "bytes")
    print("Weight         :", tx["weight"])
    print("Fee            :", tx["fee"], "Satoshis")

    print("\n----------- INPUTS -----------")

    for i, vin in enumerate(tx["vin"], start=1):
        print(f"\nInput {i}")

        if "prevout" in vin:
            print("Address :", vin["prevout"].get("scriptpubkey_address", "Unknown"))
            print("Amount  :", vin["prevout"]["value"], "Satoshis")

    print("\n----------- OUTPUTS -----------")

    total_output = 0

    for i, vout in enumerate(tx["vout"], start=1):

        print(f"\nOutput {i}")

        print("Address :", vout.get("scriptpubkey_address", "Unknown"))
        print("Amount  :", vout["value"], "Satoshis")

        total_output += vout["value"]

    print("\n--------------------------------")

    print("Total Output :", total_output, "Satoshis")

else:
    print("Transaction not found.")