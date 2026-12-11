
from scapy.all import IP, TCP, UDP, ICMP


def analyze_packet(packet):
    """Extract network metadata without inspecting packet payloads."""

    if IP not in packet:
        return None

    ip_layer = packet[IP]

    result = {
        "source_ip": ip_layer.src,
        "destination_ip": ip_layer.dst,
        "protocol": "OTHER",
        "source_port": None,
        "destination_port": None,
        "packet_size": len(packet)
    }

    if TCP in packet:
        result["protocol"] = "TCP"
        result["source_port"] = packet[TCP].sport
        result["destination_port"] = packet[TCP].dport

    elif UDP in packet:
        result["protocol"] = "UDP"
        result["source_port"] = packet[UDP].sport
        result["destination_port"] = packet[UDP].dport

    elif ICMP in packet:
        result["protocol"] = "ICMP"

    return result
