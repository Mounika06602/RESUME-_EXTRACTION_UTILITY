from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.middleware.cors import CORSMiddleware
from app.routes import health, resume, ollama

app = FastAPI(title="Resume Information Extraction Utility", version="1.0.0")

# Add CORS middleware if needed for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the routers
app.include_router(health.router, tags=["Health"])
app.include_router(ollama.router, prefix="/api", tags=["Ollama Models"])
app.include_router(resume.router, prefix="/api", tags=["Resume Extraction"])


@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Resume Information Extraction API. Go to /docs for Swagger UI."
    }


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    # Fix Swagger UI bug for List[UploadFile] rendering as string array
    if "components" in openapi_schema and "schemas" in openapi_schema["components"]:
        for schema_name, schema in openapi_schema["components"]["schemas"].items():
            if "properties" in schema:
                for prop_name, prop in schema["properties"].items():
                    if (
                        prop.get("type") == "array"
                        and prop.get("items", {}).get("type") == "string"
                    ):
                        if prop["items"].get("contentMediaType") in [
                            "application/octet-stream",
                            "image/jpeg",
                            "image/png",
                        ]:
                            prop["items"]["format"] = "binary"

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
