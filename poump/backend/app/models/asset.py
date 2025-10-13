from sqlalchemy import Column, Integer, String, DateTime, Text
from app.db.base_class import Base
import datetime

class Asset(Base):
    __tablename__ = "asset"
    id = Column(Integer, primary_key=True, index=True)
    asset_type = Column(String, nullable=False) # "image", "video", etc.
    storage_url = Column(String, nullable=False)
    generation_prompt = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.datetime.utcnow)