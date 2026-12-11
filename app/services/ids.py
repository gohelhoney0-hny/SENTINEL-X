
SUSPICIOUS_PORTS = {
    23,     # Telnet
    4444,   # Commonly used in security testing
    3389,   # Remote Desktop
    445     # SMB
}


def detect_threat(packet_data):

    alerts = []

    destination_port = packet_data.get("destination_port")
    packet_size = packet_data.get("packet_size", 0)

    # Check suspicious destination ports
    if destination_port in SUSPICIOUS_PORTS:
        alerts.append({
            "type": "Suspicious Port",
            "severity": "Medium",
            "description": (
                f"Traffic detected on port {destination_port}"
            )
        })

    # Check unusually large packets
    if packet_size > 1400:
        alerts.append({
            "type": "Large Packet",
            "severity": "Low",
            "description": (
                f"Unusually large packet: {packet_size} bytes"
            )
        })

    return {
        "source_ip": packet_data.get("source_ip"),
        "destination_ip": packet_data.get("destination_ip"),
        "threat_detected": len(alerts) > 0,
        "alerts": alerts
    }
