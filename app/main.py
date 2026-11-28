import os
import logging
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional

from app.routes import health, resume, ollama


# Configure application-level logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Load environment variables
load_dotenv()

# Initialize the FastAPI application with metadata
app = FastAPI(
    title="Resume Information Extraction Utility",
    description="A tool to extract information from resumes using Ollama models.",
    version="1.0.0",
)
 
# Add CORS middleware to allow cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
 #import and include routers after app is created
app.include_router(health.router, tags=["Health"])
app.include_router(ollama.router, prefix="/api", tags=["Ollama Models"])
app.include_router(resume.router, prefix="/api", tags=["Resume Extraction"])
 
logger.info("App startup complete.")
 
 
# Define the root endpoint to provide a welcome message
@app.get("/")
def read_root():
    try:
        # Return a simple welcome JSON response
        return {
            "message": "Welcome to the Resume Information Extraction API. Go to /docs for Swagger UI."
        }
    except Exception as e:
        logger.error(f"error in read_root: {e}", exc_info=True)
        return {"error": "Something went wrong"}
 
 
# defined before use, since app.openapi = custom_openapi needs it to already exist
def custom_openapi():
    try:
        if app.openapi_schema:
            return app.openapi_schema
     
        openapi_schema = get_openapi(
            title=app.title,
            version=app.version,
            description=app.description,
            routes=app.routes,
        )
     
        schemas = openapi_schema.get("components", {}).get("schemas", {})
        file_types = {"application/octet-stream", "image/jpeg", "image/png"}
     
        for schema in schemas.values():
            for prop in schema.get("properties", {}).values():
                if prop.get("type") == "array" and prop.get("items", {}).get("type") == "string":
                    if prop["items"].get("contentMediaType") in file_types:
                        prop["items"]["format"] = "binary"
     
        app.openapi_schema = openapi_schema
        return app.openapi_schema
    except Exception as e:
        logger.error(f"error in custom_openapi: {e}", exc_info=True)
        return {}
 
 
app.openapi = custom_openapi