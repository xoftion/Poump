from typing import Optional

from pydantic import BaseModel


class AssetBase(BaseModel):
    asset_type: str
    storage_url: str
    generation_prompt: Optional[str] = None


class AssetCreate(AssetBase):
    pass


class AssetUpdate(AssetBase):
    pass


class AssetInDBBase(AssetBase):
    id: int

    class Config:
        from_attributes = True


class Asset(AssetInDBBase):
    pass