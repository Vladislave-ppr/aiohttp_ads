from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from .database import Base

class Ad(Base):
    __tablename__ = "ads"
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    owner = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
