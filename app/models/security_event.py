
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone

from app.database import Base


class SecurityEvent(Base):

    __tablename__ = "security_events"

    id = Column(Integer, primary_key=True, index=True)

    source_ip = Column(String, nullable=False)
    destination_ip = Column(String, nullable=False)

    risk_score = Column(Integer, nullable=False)
    risk_level = Column(String, nullable=False)

    threat_detected = Column(String, default="True")

    detected_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
