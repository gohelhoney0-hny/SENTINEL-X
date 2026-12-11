
from fastapi import FastAPI
from scapy.all import IP, TCP, UDP

from app.services.network_monitor import analyze_packet
from app.services.ids import detect_threat
from app.services.threat_analyzer import calculate_threat_score

app = FastAPI(
    title="SENTINEL-X",
    description="Network Threat Detection and Monitoring System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "project": "SENTINEL-X",
        "status": "Online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "SENTINEL-X API"
    }


@app.get("/monitor/sample")
def monitor_sample():

    sample_packet = (
        IP(src="192.168.1.10", dst="192.168.1.20")
        / TCP(sport=5000, dport=80)
    )

    result = analyze_packet(sample_packet)

    return {
        "message": "Sample packet analyzed successfully",
        "packet": result
    }

@app.get("/ids/test")
def ids_test():

    sample_packet = {
        "source_ip": "192.168.1.10",
        "destination_ip": "192.168.1.20",
        "protocol": "TCP",
        "source_port": 5000,
        "destination_port": 4444,
        "packet_size": 1200
    }

    result = detect_threat(sample_packet)

    return {
        "message": "IDS analysis completed",
        "result": result
    }

@app.get("/threat/analyze")
def analyze_threat():

    sample_packet = {
        "source_ip": "192.168.1.10",
        "destination_ip": "192.168.1.20",
        "protocol": "TCP",
        "source_port": 5000,
        "destination_port": 4444,
        "packet_size": 1500
    }

    ids_result = detect_threat(sample_packet)

    threat_result = calculate_threat_score(
        sample_packet,
        ids_result
    )

    return {
        "message": "Threat analysis completed",
        "analysis": threat_result
    }
