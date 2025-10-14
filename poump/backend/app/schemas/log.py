from typing import Optional, Any

from pydantic import BaseModel
import datetime

class LogBase(BaseModel):
    level: str
    message: str
    source: Optional[str] = None
    details: Optional[Any] = None


class LogCreate(LogBase):
    pass


class LogUpdate(LogBase):
    pass


class LogInDBBase(LogBase):
    id: int
    timestamp: datetime.datetime

    class Config:
        from_attributes = True


class Log(LogInDBBase):
    pass