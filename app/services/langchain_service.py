from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import PydanticOutputParser
from app.models import ResumeData
import json
import re

parser = PydanticOutputParser(pydantic_object=ResumeData)
llm = ChatOllama(base_url="http://127.0.0.1:11434", model="gemma3:4b", temperature=0.0)

prompt_template = PromptTemplate(
    template="""You are an expert Resume Information Extractor. Your task is to extract ALL relevant information from the provided resume text and map it accurately to the JSON structure.

CRITICAL INSTRUCTIONS:
1. SEARCH CAREFULLY for Education, Certifications, Projects, and Employment History. DO NOT leave them empty if the text contains any information about them.
2. For arrays (employment_history, education_details, skills, projects, certifications, languages), extract EVERY item found in the text. If there are multiple items, list them all in the array.
3. `full_name`, `mobile_number`, `location_address`, and `skills` are very important. Look at the top of the resume for contact info.
4. Extract skills into technical_skills, soft_skills, and tools_and_technologies.
5. Pay special attention to 'education_details' (degrees, colleges, years) and 'certifications' (courses, certs). These are often missed but are extremely important.
6. If a field is truly completely missing from the text, you may use null or an empty array.

{format_instructions}

Resume Text to Extract:
\"\"\"
{text}
\"\"\"
""",
    input_variables=["text"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

# Create the extraction chain with the parser
extraction_chain = prompt_template | llm | parser

def extract_resume_info(text: str) -> dict:
    """
    Sends the extracted resume text to Ollama via LangChain and expects a JSON response
    matching the ResumeData Pydantic schema.
    """
    try:
        # The chain handles inference and robust Pydantic parsing
        result: ResumeData = extraction_chain.invoke({"text": text})
        
        # In case the model returns None when it fails completely
        if not result:
            result = ResumeData()
            
        # Fallback regex for email if LLM failed to extract it
        if not result.email_address:
            email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
            match = re.search(email_pattern, text)
            if match:
                result.email_address = match.group(0)
                
        return result.model_dump()
    except Exception as e:
        print(f"Error during LangChain extraction: {e}")
        # Fallback to an empty schema if it fails
        return ResumeData().model_dump()
