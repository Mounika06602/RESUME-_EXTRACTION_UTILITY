from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import asyncio
from app.utils.extractors import (
    extract_text_from_pdf,
    extract_text_from_docx,
    extract_text_from_odt,
    extract_text_from_doc,
)
from app.services.langchain_service import extract_resume_info_async

router = APIRouter()


async def process_single_resume(file: UploadFile) -> dict:
    """Helper function to process a single resume file asynchronously."""
    filename = file.filename.lower() if file.filename else "unknown"
    allowed_extensions = {
        ".pdf",
        ".docx",
        ".doc",
        ".odt",
    }

    if not any(filename.endswith(ext) for ext in allowed_extensions):
        return {
            "filename": filename,
            "status": "error",
            "message": f"Unsupported file type. Allowed types: {', '.join(allowed_extensions)}",
        }

    try:
        file_bytes = await file.read()
        text = ""

        # Extract text based on file type
        if filename.endswith(".pdf"):
            text = extract_text_from_pdf(file_bytes)
        elif filename.endswith(".docx"):
            text = extract_text_from_docx(file_bytes)
        elif filename.endswith(".doc"):
            text = extract_text_from_doc(file_bytes)
        elif filename.endswith(".odt"):
            text = extract_text_from_odt(file_bytes)

        if not text:
            return {
                "filename": filename,
                "status": "error",
                "message": "Could not extract text. File might be empty.",
            }

        # Process text with Ollama asynchronously
        extracted_info = await extract_resume_info_async(text)

        return {"filename": filename, "status": "success", "data": extracted_info}

    except Exception as e:
        return {"filename": filename, "status": "error", "message": str(e)}


@router.post("/extract")
async def parse_resume(file: UploadFile = File(...)):
    """
    Endpoint to upload a single resume and return structured JSON information.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    result = await process_single_resume(file)
    if result["status"] == "error":
        raise HTTPException(status_code=400, detail=result["message"])

    return result["data"]


@router.post("/batch-extract")
async def batch_extract_resumes(files: List[UploadFile] = File(...)):
    """
    Endpoint to handle bulk processing of multiple resumes at once.
    Processes files concurrently and returns a compiled array of results.
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")

    # Process all files concurrently
    tasks = [process_single_resume(file) for file in files]
    results = await asyncio.gather(*tasks)

    # Return array of results with tracking data
    return {"total_processed": len(files), "results": results}
