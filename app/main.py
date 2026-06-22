from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.utils.extractors import (
    extract_text_from_pdf, 
    extract_text_from_docx,
    extract_text_from_txt,
    extract_text_from_xml,
    extract_text_from_rtf,
    extract_text_from_odt,
    extract_text_from_doc
)
from app.services.langchain_service import extract_resume_info

app = FastAPI(title="Resume Information Extraction Utility", version="1.0.0")

# Add CORS middleware if needed for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Resume Information Extraction API. Go to /docs for Swagger UI."}

import urllib.request
import urllib.error

@app.get("/health")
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
        
    return {
        "api_status": "healthy",
        "ollama_status": ollama_status
    }

@app.post("/api/extract-resume")
async def parse_resume(file: UploadFile = File(...)):
    """
    Endpoint to upload a PDF or DOCX resume and return structured JSON information.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    filename = file.filename.lower()
    allowed_extensions = {'.pdf', '.docx', '.doc', '.txt', '.rtf', '.json', '.xml', '.md', '.odt'}
    if not any(filename.endswith(ext) for ext in allowed_extensions):
        raise HTTPException(status_code=400, detail=f"Unsupported file type. Allowed types: {', '.join(allowed_extensions)}")
    
    try:
        file_bytes = await file.read()
        
        # Extract text based on file type
        if filename.endswith('.pdf'):
            text = extract_text_from_pdf(file_bytes)
        elif filename.endswith('.docx'):
            text = extract_text_from_docx(file_bytes)
        elif filename.endswith('.doc'):
            text = extract_text_from_doc(file_bytes)
        elif filename.endswith('.rtf'):
            text = extract_text_from_rtf(file_bytes)
        elif filename.endswith('.odt'):
            text = extract_text_from_odt(file_bytes)
        elif filename.endswith('.xml'):
            text = extract_text_from_xml(file_bytes)
        elif filename.endswith(('.txt', '.json', '.md')):
            text = extract_text_from_txt(file_bytes)
            
        if not text:
            raise HTTPException(status_code=400, detail="Could not extract text from the provided file. It might be empty or scanned as an image.")
            
        # Process text with Ollama
        extracted_info = extract_resume_info(text)
        
        return extracted_info
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred processing the file: {str(e)}")
