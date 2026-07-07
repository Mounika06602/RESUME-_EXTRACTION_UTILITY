from fastapi import APIRouter, HTTPException
import urllib.request
import urllib.error
import json

router = APIRouter()


@router.get("/models")
def get_models():
    """
    List all downloaded models available in the local Ollama instance.
    Allows a frontend application to populate a dropdown menu so users can choose which LLM to use.
    """
    try:
        # Request the local Ollama API for available models
        req = urllib.request.Request("http://127.0.0.1:11434/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.getcode() == 200:
                data = json.loads(response.read().decode("utf-8"))
                # We return the raw models list from Ollama which includes name, size, digest, etc.
                return {"models": data.get("models", [])}
            else:
                raise HTTPException(
                    status_code=502, detail="Failed to fetch models from Ollama."
                )
    except urllib.error.URLError as e:
        raise HTTPException(
            status_code=503, detail=f"Ollama server is unreachable: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
