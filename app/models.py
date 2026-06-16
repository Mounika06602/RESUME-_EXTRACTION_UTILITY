from pydantic import BaseModel, Field
from typing import List, Optional, Any

class EmploymentHistory(BaseModel):
    company_name: Optional[str] = Field(None, description="Company Name")
    job_title: Optional[str] = Field(None, description="Job Title")
    start_date: Optional[str] = Field(None, description="Start Date")
    end_date: Optional[str] = Field(None, description="End Date")
    responsibilities: Optional[List[str]] = Field(default_factory=list, description="List of responsibilities or achievements")

class EducationDetails(BaseModel):
    degree: Optional[str] = Field(None, description="Degree or Qualification")
    institution_name: Optional[str] = Field(None, description="Institution Name")
    graduation_year: Optional[str] = Field(None, description="Graduation Year")

class Skills(BaseModel):
    technical_skills: Optional[List[str]] = Field(default_factory=list, description="Technical Skills")
    soft_skills: Optional[List[str]] = Field(default_factory=list, description="Soft Skills")
    tools_and_technologies: Optional[List[str]] = Field(default_factory=list, description="Tools and Technologies")

class Project(BaseModel):
    name: Optional[str] = Field(None, description="Project Name")
    description: Optional[str] = Field(None, description="Project Description")

class ResumeData(BaseModel):
    full_name: Optional[str] = Field(None, description="Full Name")
    email_address: Optional[str] = Field(None, description="The candidate's exact email address (e.g., name@example.com). CRITICAL: Ensure you extract this accurately if present.")
    mobile_number: Optional[str] = Field(None, description="Mobile Number")
    location_address: Optional[str] = Field(None, description="Location / Address")
    professional_summary: Optional[str] = Field(None, description="Professional Summary, Profile Summary, or Objective (if available)")
    employment_history: Optional[List[EmploymentHistory]] = Field(default_factory=list, description="Employment History")
    education_details: Optional[List[EducationDetails]] = Field(default_factory=list, description="Education Details")
    skills: Optional[Skills] = Field(default_factory=Skills, description="Skills")
    certifications: Optional[List[str]] = Field(default_factory=list, description="List of certifications (if available)")
    projects: Optional[List[Project]] = Field(default_factory=list, description="List of projects (if available)")
    languages_known: Optional[List[str]] = Field(default_factory=list, description="Languages Known (if available)")
