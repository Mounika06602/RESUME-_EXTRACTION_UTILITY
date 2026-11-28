import os
import logging
import httpx
from fastapi import APIRouter, HTTPException
from app.core.logger import log
from fastapi.responses import JSONResponse
from app.config import config
from dotenv import load_dotenv
from fastapi import status
import re


 
load_dotenv()
#configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


# Initialize the API router for Ollama-related endpoints
router = APIRouter()
 


 
 
@router.get("/models")
async def get_models():
    """
    List all downloaded models available in the local Ollama instance,
    so a frontend can show them in a dropdown for the user to pick from.
    """
    try:
        # Make a request to the local Ollama API to fetch available models
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{config.OLLAMA_BASE_URL}/api/tags")
 
        if response.status_code != 200:
            log.error(f"Ollama returned non-200 status: {response.status_code}")
            raise HTTPException(status_code=502, detail="Failed to fetch models from Ollama.")
 
        # Parse the JSON response and return the list of models
        data = response.json()
        return {"models": data.get("models", [])}
 
    except httpx.RequestError as e:
        log.error(f"Failed to connect to Ollama: {e}")
        raise HTTPException(status_code=503, detail="Ollama server is unreachable.")
    except Exception as e:
        log.error(f"Unexpected error fetching Ollama models: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error.")