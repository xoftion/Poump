from sqlalchemy import Column, Integer, String, DateTime, Text, JSON
from app.db.base_class import Base
import datetime

class Log(Base):
    __tablename__ = "log"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    level = Column(String, nullable=False) # "INFO", "WARNING", "ERROR"
    message = Column(Text, nullable=False)
    source = Column(String, nullable=True) # e.g., "agent", "api", "scheduler"
    details = Column(JSON, nullable=True)