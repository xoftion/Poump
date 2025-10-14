from typing import Optional

from pydantic import BaseModel


class AccountBase(BaseModel):
    platform: str
    app_id: Optional[str] = None


class AccountCreate(AccountBase):
    app_secret: str
    access_token: str


class AccountUpdate(AccountBase):
    app_secret: Optional[str] = None
    access_token: Optional[str] = None


class AccountInDBBase(AccountBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True


class Account(AccountInDBBase):
    pass