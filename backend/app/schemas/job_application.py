from pydantic import BaseModel, Field, HttpUrl
from typing import Optional
from datetime import date, datetime

class JobApplicationBase(BaseModel):
    company_name: str = Field(..., min_length=1, max_length=255)
    job_title: str = Field(..., min_length=1, max_length=255)
    location: Optional[str] = Field(None, max_length=255)
    job_url: Optional[str] = Field(None, max_length=1000)
    salary_min: Optional[float] = Field(None, ge=0)
    salary_max: Optional[float] = Field(None, ge=0)
    status: str = Field(default="Interested", max_length=50)
    date_applied: Optional[date] = None
    interview_date: Optional[date] = None
    notes: Optional[str] = None

class JobApplicationCreate(JobApplicationBase):
    pass

class JobApplicationUpdate(BaseModel):
    company_name: Optional[str] = Field(None, min_length=1, max_length=255)
    job_title: Optional[str] = Field(None, min_length=1, max_length=255)
    location: Optional[str] = Field(None, max_length=255)
    job_url: Optional[str] = Field(None, max_length=1000)
    salary_min: Optional[float] = Field(None, ge=0)
    salary_max: Optional[float] = Field(None, ge=0)
    status: Optional[str] = Field(None, max_length=50)
    date_applied: Optional[date] = None
    interview_date: Optional[date] = None
    notes: Optional[str] = None

class JobApplicationResponse(JobApplicationBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class JobApplicationSearch(BaseModel):
    query: Optional[str] = None
    company: Optional[str] = None
    status: Optional[str] = None
    location: Optional[str] = None
    sort_by: Optional[str] = Field(default="date_applied", pattern="^(date_applied|company_name|status|created_at)$")
    sort_order: Optional[str] = Field(default="desc", pattern="^(asc|desc)$")

class DashboardStats(BaseModel):
    total_applications: int
    applications_this_month: int
    interviews: int
    offers: int
    rejections: int
    applications_by_status: dict
