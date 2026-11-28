from fastapi import UploadFile, HTTPException
from app.config import config
from app.core.logger import log

class FileValidator:
    # Static method to validate the uploaded resume file
    @staticmethod
    async def validate(file: UploadFile):
        try:
            # check if there is a filename
            if not file.filename:
                log.warning("No filename found")
                raise HTTPException(status_code=400, detail="No file provided")

            # Extract lowercase filename to perform extension checks
            filename = file.filename.lower()
            
            # check the file extension using a simple loop against allowed extensions in config
            is_valid_ext = False
            for ext in config.ALLOWED_EXTENSIONS:
                if filename.endswith(ext):
                    is_valid_ext = True
                    break
                    
            if not is_valid_ext:
                log.warning(f"Invalid extension for file: {filename}")
                raise HTTPException(status_code=400, detail="Unsupported file type")

            # Check MIME type
            if file.content_type not in config.ALLOWED_MIME_TYPES:
                log.warning(f"Invalid MIME type for file: {file.content_type}")
                raise HTTPException(status_code=400, detail="Unsupported MIME type")

            # check file size by reading its contents into memory
            try:
                file_bytes = await file.read()
                file_size = len(file_bytes)
            except Exception as e:
                log.error(f"Error while reading file: {e}", exc_info=True)
                raise HTTPException(status_code=500, detail="Failed to read file")
            
            if file_size > config.MAX_FILE_SIZE_BYTES:
                log.warning("File is too big")
                raise HTTPException(status_code=400, detail="File too large")
                
            if file_size == 0:
                log.warning("Empty file")
                raise HTTPException(status_code=400, detail="File is empty")

            # go back to start of file so it can be read again later in the processing pipeline
            try:
                await file.seek(0)
            except Exception as e:
                log.error(f"Error while seeking file: {e}", exc_info=True)
                
            return file_bytes
        except HTTPException as he:
            # Re-raise HTTPExceptions so they get returned properly
            raise he
        except Exception as e:
            log.error(f"Some other error in validation: {e}", exc_info=True)
            raise HTTPException(status_code=500, detail="Validation failed")
