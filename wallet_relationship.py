import requests

wallet = input("Enter Bitcoin Wallet Address: ")

url = f"https://blockstream.info/api/address/{wallet}/txs"

response = requests.get(url)

if response.status_code == 200:

    transactions = response.json()

    print("\n========== WALLET RELATIONSHIP REPORT ==========\n")

    print("Total Transactions Retrieved:", len(transactions))

    incoming_addresses = set()
    outgoing_addresses = set()

    for tx in transactions:

        # Sender addresses
        for vin in tx["vin"]:
            if "prevout" in vin:
                address = vin["prevout"].get("scriptpubkey_address")
                if address:
                    outgoing_addresses.add(address)

        # Receiver addresses
        for vout in tx["vout"]:
            address = vout.get("scriptpubkey_address")
            if address:
                incoming_addresses.add(address)

    print("\nUnique Sending Addresses:")
    for addr in outgoing_addresses:
        print(addr)

    print("\nUnique Receiving Addresses:")
    for addr in incoming_addresses:
        print(addr)

    print("\nSummary")
    print("----------------------------")
    print("Sending Addresses :", len(outgoing_addresses))
    print("Receiving Addresses:", len(incoming_addresses))

else:
    print("Invalid wallet or API error.")