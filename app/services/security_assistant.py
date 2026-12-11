
def generate_security_advice(threat_result, ids_result):

    risk_level = threat_result.get("risk_level", "LOW")
    risk_score = threat_result.get("risk_score", 0)

    recommendations = []

    for alert in ids_result.get("alerts", []):

        if alert["type"] == "Suspicious Port":
            recommendations.append(
                "Investigate the service using this destination port. "
                "Disable or restrict it if it is not required."
            )

        elif alert["type"] == "Large Packet":
            recommendations.append(
                "Inspect packet patterns and check for unusual "
                "traffic volume or fragmentation."
            )

    if risk_level == "HIGH":
        summary = (
            "High-risk network activity detected. "
            "Investigate the source and destination immediately."
        )

    elif risk_level == "MEDIUM":
        summary = (
            "Potentially suspicious activity detected. "
            "Review the network event."
        )

    else:
        summary = (
            "No suspicious indicators were identified "
            "by the current detection rules."
        )

    if not recommendations:
        recommendations.append(
            "Continue monitoring network activity."
        )

    return {
        "assistant": "SENTINEL-X Security Assistant",
        "risk_score": risk_score,
        "risk_level": risk_level,
        "explanation": summary,
        "recommendations": recommendations
    }
