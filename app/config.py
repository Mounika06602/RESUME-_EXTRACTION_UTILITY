import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration class to store application settings
class Config:
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    # 5 mb max size
    MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024
    
    ALLOWED_EXTENSIONS = {".pdf", ".docx", ".doc"}
    ALLOWED_MIME_TYPES = {
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/msword"
    }

# Instantiate a global config object for use across the application
config = Config()
