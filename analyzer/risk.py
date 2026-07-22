def calculate_risk(tx_count, balance):

    score = 0

    if tx_count > 1000:
        score += 40

    if balance > 100000000:
        score += 30

    if tx_count > 5000:
        score += 30

    return score