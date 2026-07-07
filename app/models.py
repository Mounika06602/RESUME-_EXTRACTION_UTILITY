from pydantic import BaseModel, Field
from typing import List, Optional


class EmploymentHistory(BaseModel):
    company_name: Optional[str] = Field(None, description="Company Name")
    job_title: Optional[str] = Field(None, description="Job Title")
    start_date: Optional[str] = Field(None, description="Start Date")
    end_date: Optional[str] = Field(None, description="End Date")

class EducationDetails(BaseModel):
    degree: Optional[str] = Field(None, description="Degree or Qualification")
    institution_name: Optional[str] = Field(None, description="Institution Name")
    graduation_year: Optional[str] = Field(None, description="Graduation Year")

class Skills(BaseModel):
    technical_skills: List[str] = Field(
        default_factory=list, description="ALL Programming Languages, Frameworks, and Tools (e.g. Python, SQL, Java, Git)"
    )
    soft_skills: List[str] = Field(
        default_factory=list, description="Important soft skills (leadership, communication, etc.)"
    )


class ResumeData(BaseModel):
    name: Optional[str] = Field(None, description="Full Name")
    email_address: Optional[str] = Field(
        None,
        description="The candidate's exact email address (e.g., name@example.com). CRITICAL: Ensure you extract this accurately if present.",
    )
    mobile_number: Optional[str] = Field(None, description="Mobile Number")
    professional_summary: Optional[str] = Field(
        None,
        description="EXACT EXTRACTION ONLY: Extract the 'Professional Summary' or 'Objective' exactly as written. If the resume does not explicitly have a summary section, YOU MUST RETURN null. DO NOT write or generate a summary yourself.",
    )
    employment_history: List[EmploymentHistory] = Field(
        default_factory=list, description="Extract jobs from these sections: [Professional Experience, Work Experience, Employment History, Experience, Internships]"
    )
    education: List[EducationDetails] = Field(
        default_factory=list, description="Education Details"
    )
    skills: Skills = Field(default_factory=Skills, description="Skills")
    certifications: List[str] = Field(
        default_factory=list, description="List of ALL items from the 'Certifications' or 'Certificates' sections. MUST EXTRACT EVERY SINGLE ONE."
    )
    projects: List[str] = Field(
        default_factory=list,
        description="List of ALL project names mentioned in the resume. Return ONLY the titles/names as strings.",
    )
    languages_known: List[str] = Field(
        default_factory=list, description="SPOKEN/HUMAN Languages Known (e.g. English, Telugu, Hindi). DO NOT put programming languages here!"
    )
