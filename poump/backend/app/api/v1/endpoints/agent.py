from fastapi import APIRouter, Depends
from app.services.agent.scheduler import scheduler
from app.api import deps
from app import models

router = APIRouter()

@router.post("/start")
def start_agent(current_user: models.User = Depends(deps.get_current_active_superuser)):
    """
    Start the intelligent agent.
    """
    if not scheduler.running:
        scheduler.start()
    return {"status": "Agent started"}

@router.post("/stop")
def stop_agent(current_user: models.User = Depends(deps.get_current_active_superuser)):
    """
    Stop the intelligent agent.
    """
    if scheduler.running:
        scheduler.shutdown()
    return {"status": "Agent stopped"}

@router.get("/status")
def get_agent_status(current_user: models.User = Depends(deps.get_current_active_user)):
    """
    Get the status of the intelligent agent.
    """
    return {"running": scheduler.running}