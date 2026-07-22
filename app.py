import streamlit as st
import requests
from analyzer.risk import calculate_risk

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="CryptoTrace - Blockchain Investigation Platform",
    page_icon="🔗",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🔗 CryptoTrace")

st.sidebar.markdown("""
### Blockchain Investigation Platform

**Modules**

🏠 Dashboard

💰 Wallet Analyzer

🔍 Transaction Analysis

📄 PDF Reports

⚠️ Risk Assessment
""")

st.sidebar.markdown("---")

st.sidebar.info(
    "Developed using Python, Streamlit and Blockstream API."
)

# ---------------- HEADER ---------------- #

st.title("🔗 CryptoTrace")
st.subheader("Professional Blockchain Investigation Platform")

st.write(
    "Analyze Bitcoin wallets, calculate risk score and generate investigation reports."
)

st.divider()

# ---------------- INPUT ---------------- #

wallet = st.text_input(
    "Enter Bitcoin Wallet Address",
    placeholder="Example: 1KFHE7w8BhaENAswwryaoccDb6qcT6DbYY"
)

# ---------------- ANALYZE BUTTON ---------------- #

if st.button("🚀 Analyze Wallet"):

    if wallet == "":
        st.warning("Please enter a wallet address.")

    else:

        url = f"https://blockstream.info/api/address/{wallet}"

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            stats = data["chain_stats"]

            funded = stats["funded_txo_sum"]

            spent = stats["spent_txo_sum"]

            balance = funded - spent

            tx_count = stats["tx_count"]

            btc_balance = balance / 100000000

            risk = calculate_risk(tx_count, balance)

            st.success("✅ Wallet Found Successfully")

            st.divider()

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Transactions",
                    f"{tx_count:,}"
                )

                st.metric(
                    "Funded",
                    f"{funded:,} Satoshi"
                )

            with col2:

                st.metric(
                    "Spent",
                    f"{spent:,} Satoshi"
                )

                st.metric(
                    "Balance",
                    f"{balance:,} Satoshi"
                )

            with col3:

                st.metric(
                    "Balance (BTC)",
                    f"{btc_balance:.8f}"
                )

                st.metric(
                    "Risk Score",
                    f"{risk}/100"
                )

            st.divider()

            if risk < 30:

                st.success("🟢 Risk Level : LOW")

            elif risk < 70:

                st.warning("🟡 Risk Level : MEDIUM")

            else:

                st.error("🔴 Risk Level : HIGH")

            st.divider()

            st.subheader("📄 Investigation Report")

            try:

                with open("Blockchain_Report.pdf", "rb") as pdf:

                    st.download_button(
                        label="⬇️ Download Investigation Report",
                        data=pdf,
                        file_name="Blockchain_Report.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )

            except FileNotFoundError:

                st.info(
                    "Generate Blockchain_Report.pdf first using report_generator.py"
                )

        else:

            st.error("❌ Invalid Wallet Address")

# ---------------- FOOTER ---------------- #

st.divider()

st.markdown(
"""
### About

CryptoTrace is a blockchain investigation platform developed using:

- Python
- Streamlit
- Blockstream API
- ReportLab

Developed for Blockchain Investigation, Cyber Security and Cryptocurrency Analysis.
"""
)