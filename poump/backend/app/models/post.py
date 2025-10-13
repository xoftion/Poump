from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import datetime

class Post(Base):
    __tablename__ = "post"
    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True, nullable=False) # e.g., "instagram", "facebook", "threads"

    # Content
    caption = Column(Text, nullable=True)
    generated_caption_prompt = Column(Text, nullable=True)
    image_url = Column(String, nullable=True)
    generated_image_prompt = Column(Text, nullable=True)

    # Scheduling and Status
    status = Column(String, default="draft", index=True) # e.g., draft, scheduled, published, failed
    scheduled_at = Column(DateTime, nullable=True, index=True)
    published_at = Column(DateTime, nullable=True)

    # Platform specific IDs
    platform_post_id = Column(String, unique=True, index=True, nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    analytics = relationship("Analytics", back_populates="post", uselist=False, cascade="all, delete-orphan")

class Analytics(Base):
    __tablename__ = "analytics"
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("post.id"), nullable=False)

    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0) # Reposts for Threads
    saves = Column(Integer, default=0)
    impressions = Column(Integer, default=0)
    reach = Column(Integer, default=0)
    engagement_rate = Column(Integer, default=0)

    # Raw data from platform API
    raw_metrics = Column(JSON, nullable=True)

    # Timestamps
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    post = relationship("Post", back_populates="analytics")