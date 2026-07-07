from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from app.models import ResumeData
import re

# Define models in order of priority with context limits for speed
llm_primary = ChatOllama(
    base_url="http://127.0.0.1:11434", 
    model="qwen2.5:3b", 
    temperature=0.0,
    num_ctx=2048,
    num_predict=1024,
    num_thread=16, # Maximize CPU thread usage if not fully utilizing GPU
).with_structured_output(ResumeData)

llm = llm_primary

prompt_template = PromptTemplate(
    template="""Extract information from the resume text into the requested JSON schema.
Use the following strict section mapping guide to find the data:
- Top of resume -> `name`, `email_address`, `mobile_number`
- "PROFILE SUMMARY" or "Summary" -> `professional_summary`
- "PROFESSIONAL EXPERIENCE" or "Experience" -> `employment_history` (Extract all jobs/internships. Ignore responsibilities.)
- "TECHNICAL SKILLS" or "Skills" -> `skills` (Extract all programming languages & tools here.)
- "KEY PROJECTS" or "Projects" -> `projects`
- "EDUCATION" -> `education`
- "CERTIFICATIONS" -> `certifications`

Extract ALL entries for each section. Do not leave arrays empty if the resume has that section.

Resume Text:
\"\"\"
{text}
\"\"\"
""",
    input_variables=["text"],
)

# Create the extraction chain directly (parser is handled by with_structured_output)
extraction_chain = prompt_template | llm




async def extract_resume_info_async(text: str) -> dict:
    """
    Sends the extracted resume text to Ollama via LangChain asynchronously.
    """
    try:
        # The chain handles inference and structured parsing natively
        result: ResumeData = await extraction_chain.ainvoke({"text": text})

        # In case the model returns None when it fails completely
        if not result:
            result = ResumeData()

        # Fallback regex for email if LLM failed to extract it
        if not result.email_address:
            email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
            match = re.search(email_pattern, text)
            if match:
                result.email_address = match.group(0)
                
        # Fallback regex for mobile number
        if not result.mobile_number:
            phone_pattern = r"(?:\+?\d{1,3}[-\s]?)?\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}"
            match = re.search(phone_pattern, text)
            if match:
                result.mobile_number = match.group(0)

        return result.model_dump()
    except Exception as e:
        print(f"Error during async LangChain extraction: {e}")
        # Fallback to an empty schema if it fails
        return ResumeData().model_dump()
