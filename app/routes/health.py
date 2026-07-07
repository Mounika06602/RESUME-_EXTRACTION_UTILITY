from fastapi import APIRouter
import urllib.request
import urllib.error

router = APIRouter()


@router.get("/health")
def health_check():
    """
    Health check endpoint to verify if the FastAPI backend and Ollama server are running.
    """
    ollama_status = "unreachable"
    try:
        # Ping the default Ollama local port
        response = urllib.request.urlopen("http://127.0.0.1:11434/", timeout=2)
        if response.getcode() == 200:
            ollama_status = "running"
    except urllib.error.URLError:
        ollama_status = "offline"

    return {"api_status": "healthy", "ollama_status": ollama_status}
