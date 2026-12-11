
from fastapi import FastAPI
from scapy.all import IP, TCP, UDP

from app.services.network_monitor import analyze_packet
from app.services.ids import detect_threat
from app.services.threat_analyzer import calculate_threat_score
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import engine, get_db, Base
from app.models.security_event import SecurityEvent
from pydantic import BaseModel

from app.services.security_assistant import generate_security_advice

class PacketInput(BaseModel):
    source_ip: str
    destination_ip: str
    protocol: str
    source_port: int | None = None
    destination_port: int | None = None
    packet_size: int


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

Base.metadata.create_all(bind=engine)

@app.post("/events/save")
def save_security_event(db: Session = Depends(get_db)):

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

    event = SecurityEvent(
        source_ip=threat_result["source_ip"],
        destination_ip=threat_result["destination_ip"],
        risk_score=threat_result["risk_score"],
        risk_level=threat_result["risk_level"],
        threat_detected=str(threat_result["threat_detected"])
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return {
        "message": "Security event saved successfully",
        "event_id": event.id,
        "risk_score": event.risk_score,
        "risk_level": event.risk_level
    }


@app.get("/events")
def get_security_events(db: Session = Depends(get_db)):

    events = (
        db.query(SecurityEvent)
        .order_by(SecurityEvent.id.desc())
        .all()
    )

    return events

@app.post("/assistant/explain")
def assistant_explain(packet: PacketInput):

    packet_data = packet.model_dump()

    ids_result = detect_threat(packet_data)

    threat_result = calculate_threat_score(
        packet_data,
        ids_result
    )

    advice = generate_security_advice(
        threat_result,
        ids_result
    )

    return {
        "message": "Security analysis completed",
        "analysis": threat_result,
        "assistant_advice": advice
    }
