from pydantic import BaseModel, Field
from typing import List, Optional, Any

class EmploymentHistory(BaseModel):
    company_name: Optional[str] = Field(None, description="Company Name")
    job_title: Optional[str] = Field(None, description="Job Title")
    start_date: Optional[str] = Field(None, description="Start Date")
    end_date: Optional[str] = Field(None, description="End Date")
    responsibilities: List[str] = Field(default_factory=list, description="List of responsibilities or achievements")

class EducationDetails(BaseModel):
    degree: Optional[str] = Field(None, description="Degree or Qualification")
    institution_name: Optional[str] = Field(None, description="Institution Name")
    graduation_year: Optional[str] = Field(None, description="Graduation Year")

class Skills(BaseModel):
    technical_skills: List[str] = Field(default_factory=list, description="Technical Skills")
    soft_skills: List[str] = Field(default_factory=list, description="Soft Skills")
    tools_and_technologies: List[str] = Field(default_factory=list, description="Tools and Technologies")

class ResumeData(BaseModel):
    full_name: Optional[str] = Field(None, description="Full Name")
    email_address: Optional[str] = Field(None, description="The candidate's exact email address (e.g., name@example.com). CRITICAL: Ensure you extract this accurately if present.")
    mobile_number: Optional[str] = Field(None, description="Mobile Number")
    location_address: Optional[str] = Field(None, description="Location / Address")
    professional_summary: Optional[str] = Field(None, description="Professional Summary, Profile Summary, or Objective (if available)")
    employment_history: List[EmploymentHistory] = Field(default_factory=list, description="Employment History")
    education_details: List[EducationDetails] = Field(default_factory=list, description="Education Details")
    skills: Skills = Field(default_factory=Skills, description="Skills")
    certifications: List[str] = Field(default_factory=list, description="List of certifications (if available)")
    projects: List[str] = Field(default_factory=list, description="List of project names")
    languages_known: List[str] = Field(default_factory=list, description="Languages Known (if available)")
