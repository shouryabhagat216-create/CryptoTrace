import requests

# Get latest block height
height = requests.get(
    "https://blockstream.info/api/blocks/tip/height"
).text

# Get block hash
block_hash = requests.get(
    f"https://blockstream.info/api/block-height/{height}"
).text

# Get full block details
url = f"https://blockstream.info/api/block/{block_hash}"

response = requests.get(url)

block = response.json()

print("========== BLOCK DETAILS ==========")
print("Height :", block["height"])
print("Hash   :", block["id"])
print("Time   :", block["timestamp"])
print("Tx Count :", block["tx_count"])
print("Size :", block["size"], "bytes")
print("Weight :", block["weight"])