
def calculate_threat_score(packet_data, ids_result):

    score = 0
    reasons = []

    # Suspicious port detection
    for alert in ids_result.get("alerts", []):
        if alert["type"] == "Suspicious Port":
            score += 40
            reasons.append("Suspicious destination port detected")

        elif alert["type"] == "Large Packet":
            score += 20
            reasons.append("Unusually large packet detected")

    # Keep score between 0 and 100
    score = min(score, 100)

    # Classify risk
    if score >= 50:
        risk_level = "HIGH"

    elif score >= 20:
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    return {
        "source_ip": packet_data.get("source_ip"),
        "destination_ip": packet_data.get("destination_ip"),
        "risk_score": score,
        "risk_level": risk_level,
        "threat_detected": score > 0,
        "reasons": reasons
    }
