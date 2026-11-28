import os
import logging
from dotenv import load_dotenv
import httpx
from fastapi import APIRouter, HTTPException
from app.core.logger import log
from fastapi.responses import JSONResponse
from app.config import config
 
 

load_dotenv()
#configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

 

# Initialize the API router for health checks
router = APIRouter()
 
# Define a GET endpoint to check the health status of the API and Ollama service
@router.get("/health")
async def health_check():
    try:
        ollama_status = "offline"
        try:
            # Check if the Ollama service is reachable with a short timeout
            async with httpx.AsyncClient(timeout=2.0) as client:
                response = await client.get(f"{config.OLLAMA_BASE_URL}/")
                if response.status_code == 200:
                    ollama_status = "running"
        except httpx.RequestError as e:
            log.warning(f"Ollama unreachable: {e}")
 
        # Return the health status of both the API and Ollama
        return {"api_status": "healthy", "ollama_status": ollama_status}
 
    except Exception as e:
        log.error(f"Health check failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error during health check.")