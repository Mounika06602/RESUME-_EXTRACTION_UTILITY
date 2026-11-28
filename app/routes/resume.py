from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import asyncio
import logging
import os
from dotenv import load_dotenv
from fastapi import status
from app.core.validator import FileValidator
from app.core.cleaner import TextCleaner
from app.utils.extractors import TextExtractor
from app.services.langchain_service import qwen_service
from app.core.logger import log
from fastapi.responses import JSONResponse
 
load_dotenv()
#configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


# Initialize the API router for resume extraction endpoints
router = APIRouter()

# Define the maximum number of files allowed in a single batch request
MAX_BATCH_SIZE = 20


# Helper function to process a single resume file
async def process_single_resume(file: UploadFile) -> dict:
    original_filename = file.filename or "unknown"
    filename_lower = original_filename.lower()

    try:
        log.info(f"Processing started for file: {original_filename}")
        
        # Validate the uploaded file (checks extension, size, etc.)
        file_bytes = await FileValidator.validate(file)

        # Extract raw text based on the file extension
        if filename_lower.endswith(".pdf"):
            raw_text = TextExtractor.extract_from_pdf(file_bytes)
        elif filename_lower.endswith(".docx"):
            raw_text = TextExtractor.extract_from_docx(file_bytes)
        elif filename_lower.endswith(".doc"):
            raw_text = TextExtractor.extract_from_doc(file_bytes)
        else:
            return {
                "filename": original_filename,
                "status": "error",
                "message": "Unsupported file type. Use pdf, docx, or doc.",
            }

        # Check if text extraction was successful
        if not raw_text.strip():
            return {
                "filename": original_filename,
                "status": "error",
                "message": "Could not extract text. File might be empty or scanned.",
            }

        # Clean the extracted text to remove weird characters and extra spaces
        cleaned_text = TextCleaner.clean(raw_text)

        # Use the Langchain service to extract structured information from the cleaned text
        extracted_info = await qwen_service.extract(cleaned_text)

        log.info(f"Processing complete for file: {original_filename}")
        return {"filename": original_filename, "status": "success", "data": extracted_info}

    except HTTPException as he:
        return {"filename": original_filename, "status": "error", "message": he.detail}
    except Exception as e:
        log.error(f"Failed to process {original_filename}: {e}", exc_info=True)
        return {"filename": original_filename, "status": "error", "message": "Internal error during processing."}


# Define a POST endpoint for extracting information from a single resume
@router.post("/extract")
async def parse_resume(file: UploadFile = File(...)):
    try:
        if not file.filename:
            raise HTTPException(status_code=400, detail="No file provided")

        result = await process_single_resume(file)
        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["message"])

        return result["data"]

    except HTTPException:
        raise
    except Exception as e:
        log.error(f"Critical error during single extraction: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error during processing.")


# Define a POST endpoint for batch extraction from multiple resumes
@router.post("/batch-extract")
async def batch_extract_resumes(files: List[UploadFile] = File(...)):
    try:
        if not files:
            raise HTTPException(status_code=400, detail="No files provided")

        if len(files) > MAX_BATCH_SIZE:
            raise HTTPException(status_code=400, detail=f"Max {MAX_BATCH_SIZE} files per request.")

        # Process all files concurrently using asyncio.gather
        results = await asyncio.gather(*(process_single_resume(file) for file in files))

        return {"total_processed": len(files), "results": results}

    except HTTPException:
        raise
    except Exception as e:
        log.error(f"Critical error during batch extraction: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error during batch processing.")