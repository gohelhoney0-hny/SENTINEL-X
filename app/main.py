
from fastapi import FastAPI
from scapy.all import IP, TCP, UDP

from app.services.network_monitor import analyze_packet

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

