from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import requests

wallet = input("Enter Wallet Address: ")

url = f"https://blockstream.info/api/address/{wallet}"

response = requests.get(url)

styles = getSampleStyleSheet()

if response.status_code == 200:

    data = response.json()

    stats = data["chain_stats"]

    balance = stats["funded_txo_sum"] - stats["spent_txo_sum"]

    pdf = SimpleDocTemplate("Blockchain_Report.pdf")

    elements = []

    elements.append(Paragraph("<b>Blockchain Investigation Report</b>", styles["Heading1"]))
    elements.append(Paragraph(f"Wallet Address: {wallet}", styles["BodyText"]))
    elements.append(Paragraph(f"Current Balance: {balance} Satoshis", styles["BodyText"]))
    elements.append(Paragraph(f"Total Received: {stats['funded_txo_sum']} Satoshis", styles["BodyText"]))
    elements.append(Paragraph(f"Total Sent: {stats['spent_txo_sum']} Satoshis", styles["BodyText"]))
    elements.append(Paragraph(f"Transactions: {stats['tx_count']}", styles["BodyText"]))

    pdf.build(elements)

    print("Report Generated Successfully!")

else:
    print("Wallet not found.")