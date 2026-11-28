from pydantic import BaseModel, Field
from typing import List, Optional

class EmploymentHistory(BaseModel):
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class EducationDetails(BaseModel):
    degree: Optional[str] = None
    institution_name: Optional[str] = None
    graduation_year: Optional[str] = None

class Skills(BaseModel):
    technical_skills: List[str] = Field(default_factory=list)
    soft_skills: List[str] = Field(default_factory=list)

class ResumeData(BaseModel):
    name: Optional[str] = None
    email_address: Optional[str] = None
    mobile_number: Optional[str] = None
    professional_summary: Optional[str] = None
    employment_history: List[EmploymentHistory] = Field(default_factory=list)
    education: List[EducationDetails] = Field(default_factory=list)
    skills: Skills = Field(default_factory=Skills)
    certifications: List[str] = Field(default_factory=list)
    projects: List[str] = Field(default_factory=list)
    languages_known: List[str] = Field(default_factory=list)
