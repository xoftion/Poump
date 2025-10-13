from fastapi import APIRouter, Depends
from app.api import deps
from app import models

router = APIRouter()

@router.get("/")
def read_analytics(current_user: models.User = Depends(deps.get_current_active_user)):
    """
    Retrieve analytics data.
    """
    return {"message": "Analytics data will be available here."}