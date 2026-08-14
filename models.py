from typing import Optional, List
from pydantic import BaseModel, Field


class Experience(BaseModel):
    minimum_years: Optional[float] = None
    maximum_years: Optional[float] = None


class Skills(BaseModel):
    programming: List[str] = Field(default_factory=list)
    frameworks: List[str] = Field(default_factory=list)
    ai_ml: List[str] = Field(default_factory=list)
    databases: List[str] = Field(default_factory=list)
    cloud: List[str] = Field(default_factory=list)
    tools: List[str] = Field(default_factory=list)
    other: List[str] = Field(default_factory=list)


class JobDescription(BaseModel):
    job_title: Optional[str] = None
    company: Optional[str] = None

    experience: Experience
    skills: Skills

    responsibilities: List[str] = Field(default_factory=list)
    qualifications: List[str] = Field(default_factory=list)

    location: Optional[str] = None
    job_type: Optional[str] = None
    seniority: Optional[str] = None
    salary: Optional[str] = None