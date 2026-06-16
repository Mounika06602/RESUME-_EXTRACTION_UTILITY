from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import PydanticOutputParser
from app.models import ResumeData
import json
import re

# Setup the LangChain Ollama wrapper
# format="json" ensures the model responds with JSON natively
llm = ChatOllama(model="qwen2.5:3b", format="json", temperature=0.0)

# Set up the Pydantic output parser
parser = PydanticOutputParser(pydantic_object=ResumeData)

# Create the prompt template that includes the formatting instructions from the parser
prompt_template = PromptTemplate(
    template="""You are an expert Resume Information Extractor.
Extract the relevant information from the provided resume text and map it to the required schema.
If any information is missing from the resume, use `null` for strings or an empty array `[]` for lists.

{format_instructions}

Resume Text to Extract:
\"\"\"
{text}
\"\"\"
""",
    input_variables=["text"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

# Create the extraction chain
extraction_chain = prompt_template | llm | parser

def extract_resume_info(text: str) -> dict:
    """
    Sends the extracted resume text to Ollama via LangChain and expects a JSON response
    matching the ResumeData Pydantic schema.
    """
    try:
        # The chain handles prompt formatting, inference, and Pydantic parsing
        result: ResumeData = extraction_chain.invoke({"text": text})
        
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
