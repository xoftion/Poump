from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import datetime

class Account(Base):
    __tablename__ = "account"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    platform = Column(String, index=True, nullable=False) # "threads", "instagram", "facebook"

    app_id = Column(String)
    app_secret = Column(String) # Encrypted
    access_token = Column(Text) # Encrypted

    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    owner = relationship("User")