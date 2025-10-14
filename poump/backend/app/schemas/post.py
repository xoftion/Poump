from pydantic import BaseModel
from typing import Optional
import datetime

# Base schema for Post properties
class PostBase(BaseModel):
    platform: str
    caption: Optional[str] = None
    image_url: Optional[str] = None
    status: str = "draft"
    scheduled_at: Optional[datetime.datetime] = None

# Schema for creating a Post
class PostCreate(PostBase):
    pass

# Schema for updating a Post
class PostUpdate(PostBase):
    pass

# Properties shared by models stored in DB
class PostInDBBase(PostBase):
    id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime

    class Config:
        from_attributes = True

# Schema for returning a Post from the API
class Post(PostInDBBase):
    pass

# Schema for a Post stored in the DB
class PostInDB(PostInDBBase):
    pass