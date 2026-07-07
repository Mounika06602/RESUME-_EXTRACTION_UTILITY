# Resume_Information_Extraction_Utility

FastAPI-based backend for extracting structured information from resumes using LangChain and a local Ollama model.

## Overview

This project accepts resume files, extracts their text content, sends the text to an Ollama-powered LLM, and returns structured JSON output for downstream use.

The API is designed to extract these 10 fields:

1. `name`
2. `email_address`
3. `mobile_number`
4. `professional_summary`
5. `employment_history`
6. `education`
7. `skills`
8. `certifications`
9. `projects`
10. `languages_known`

## Project Structure

```text
Resume_Information_Extraction_Utility/
|
|-- venv/                     # Python virtual environment
|
|-- app/                      # Main application folder
|   |-- main.py               # FastAPI app setup, CORS, Swagger/OpenAPI customization
|   |-- models.py             # Pydantic response schema
|   |
|   |-- routes/               # API routes
|   |   |-- __init__.py
|   |   |-- health.py         # /health endpoint
|   |   |-- resume.py         # /api/extract and /api/batch-extract
|   |   `-- ollama.py         # /api/models endpoint
|   |
|   |-- services/
|   |   `-- langchain_service.py   # Prompting and Ollama integration
|   |
|   `-- utils/
|       `-- extractors.py     # File text extraction helpers
|
|-- .gitignore
|-- requirements.txt
`-- README.md
```

## Features

- Extracts structured resume data with FastAPI + LangChain + Ollama
- Supports single-file and batch resume processing
- Supports multiple resume formats
- Exposes API docs through Swagger UI
- Checks local Ollama health and available models

## Supported File Types

The API currently supports:

- `.pdf`
- `.docx`
- `.doc`
- `.odt`

## Requirements

- Python 3.10+
- Ollama installed and running locally
- A local Ollama model available

The current service is configured to use:

```text
qwen2.5:3b
```

## Installation

1. Clone or download the project.
2. Create and activate a virtual environment.
3. Install dependencies from `requirements.txt`.
4. Make sure Ollama is running locally.
5. Pull the configured model if it is not already installed.

### Install dependencies

```bash
pip install -r requirements.txt
```

### Pull the Ollama model

```bash
ollama pull qwen2.5:3b
```

## Run the API

From the project root, start the FastAPI server with:

```bash
uvicorn app.main:app --reload
```

Once running, the API is typically available at:

- `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`

## API Endpoints

### `GET /`

Returns a simple welcome message.

### `GET /health`

Checks whether:

- the FastAPI backend is healthy
- the local Ollama server is reachable

Example response:

```json
{
  "api_status": "healthy",
  "ollama_status": "running"
}
```

### `GET /api/models`

Fetches the list of models available in the local Ollama instance.

### `POST /api/extract`

Uploads a single resume file and returns structured JSON.

Form field:

- `file`

### `POST /api/batch-extract`

Uploads multiple resume files and processes them concurrently.

Form field:

- `files`

## Output Schema

The API returns JSON in this shape:

```json
{
  "name": "John Doe",
  "email_address": "john@example.com",
  "mobile_number": "+1 555 123 4567",
  "professional_summary": "Experienced software engineer...",
  "employment_history": [
    {
      "company_name": "ABC Corp",
      "job_title": "Software Engineer",
      "start_date": "2022",
      "end_date": "2024"
    }
  ],
  "education": [
    {
      "degree": "B.Tech",
      "institution_name": "XYZ University",
      "graduation_year": "2021"
    }
  ],
  "skills": {
    "technical_skills": ["Python", "FastAPI", "SQL"],
    "soft_skills": ["Communication", "Teamwork"]
  },
  "certifications": ["AWS Cloud Practitioner"],
  "projects": ["Resume Parser"],
  "languages_known": ["English", "Hindi"]
}
```

## Internal Flow

1. A resume file is uploaded to the API.
2. The file text is extracted using helpers in `app/utils/extractors.py`.
3. The extracted text is sent to the LangChain + Ollama service.
4. The response is validated using the Pydantic schema in `app/models.py`.
5. Structured JSON is returned to the client.

## Notes

- The API uses CORS middleware with open origins.
- Swagger/OpenAPI is customized to better handle file upload rendering.
- Email and mobile number include regex fallback extraction if the model misses them.
- Legacy `.doc` extraction depends on Microsoft Word COM automation on Windows.

## Main Dependencies

- `fastapi`
- `uvicorn[standard]`
- `python-multipart`
- `PyMuPDF`
- `python-docx`
- `langchain`
- `langchain-ollama`
- `pydantic`
- `striprtf`
- `odfpy`
- `beautifulsoup4`
- `lxml`
- `pywin32`

## Future Improvements

- Add automated API tests
- Add environment-based configuration for model selection
- Improve logging and error handling
- Add optional frontend integration
