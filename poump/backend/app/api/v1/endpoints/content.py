from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.services.ai_content.gemini import gemini_generator
from app.api import deps
from app import models

router = APIRouter()

class TextPrompt(BaseModel):
    prompt: str

class ImagePrompt(BaseModel):
    prompt: str

@router.post("/generate-text", response_model=str)
def generate_text(
    prompt: TextPrompt,
    current_user: models.User = Depends(deps.get_current_active_user)
):
    """
    Generate text using the AI content generator.
    """
    if not gemini_generator:
        raise HTTPException(status_code=503, detail="AI service not configured")
    return gemini_generator.generate_text(prompt.prompt)

@router.post("/generate-image", response_model=str)
def generate_image(
    prompt: ImagePrompt,
    current_user: models.User = Depends(deps.get_current_active_user)
):
    """
    Generate an image using the AI content generator.
    """
    if not gemini_generator:
        raise HTTPException(status_code=503, detail="AI service not configured")
    return gemini_generator.generate_image(prompt.prompt)