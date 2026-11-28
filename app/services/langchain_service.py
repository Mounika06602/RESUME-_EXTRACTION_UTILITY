from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from app.models import ResumeData
import json
import asyncio
from app.config import config
from app.core.logger import log

class QwenExtractionService:
    def __init__(self):
        # Initialize the ChatOllama model with configuration settings
        self.llm = ChatOllama(
            base_url=config.OLLAMA_BASE_URL, 
            model=config.OLLAMA_MODEL, 
            temperature=0.0,
            num_ctx=4096,
            num_predict=1536,
            format="json" # request output strictly in JSON format
        )
        
        # Define the prompt template instructing the model on how to extract and structure data
        self.prompt = PromptTemplate(
            template="""Extract information from the resume text into JSON format.
Return ONLY valid JSON.
Extract only information explicitly available in the resume. 
Do not guess, infer, or hallucinate missing information. If a value is not present, leave it as null or an empty array.

JSON SCHEMA:
{{
  "name": "Full name",
  "email_address": "Email address",
  "mobile_number": "Phone number",
  "professional_summary": "Professional summary or objective",
  "employment_history": [
    {{
      "company_name": "string",
      "job_title": "string",
      "start_date": "string",
      "end_date": "string"
    }}
  ],
  "education": [
    {{
      "degree": "string",
      "institution_name": "string",
      "graduation_year": "string"
    }}
  ],
  "skills": {{
    "technical_skills": ["string"],
    "soft_skills": ["string"]
  }},
  "certifications": ["string"],
  "projects": ["string"],
  "languages_known": ["string"]
}}

RESUME TEXT:
{text}
""",
            input_variables=["text"],
        )
        self.chain = self.prompt | self.llm

    # Asynchronous method to run the extraction pipeline with built-in retries
    async def extract(self, text: str, max_retries: int = 2) -> dict:
        for attempt in range(max_retries + 1):
            try:
                # Invoke the LangChain pipeline to get a response from the LLM
                response = await self.chain.ainvoke({"text": text})
                raw_output = response.content
                
                # clean up json string if needed
                if raw_output.startswith("```json"):
                    raw_output = raw_output.replace("```json", "").replace("```", "").strip()
                elif raw_output.startswith("```"):
                    raw_output = raw_output.replace("```", "").strip()
                
                # Parse the cleaned string into a JSON dictionary and validate against Pydantic model
                parsed_json = json.loads(raw_output)
                validated_data = ResumeData(**parsed_json)
                
                return validated_data.model_dump()
                
            except Exception as e:
                log.warning(f"Error on attempt {attempt}: {e}")
                if attempt < max_retries:
                    await asyncio.sleep(1)
                
        # If all retries fail, return a default empty dictionary based on the ResumeData model
        return ResumeData().model_dump()

qwen_service = QwenExtractionService()
