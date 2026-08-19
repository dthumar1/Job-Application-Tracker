from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Date
from sqlalchemy.sql import func
from app.database.database import Base

class JobApplication(Base):
    __tablename__ = "job_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(255), nullable=False, index=True)
    job_title = Column(String(255), nullable=False)
    location = Column(String(255), nullable=True, index=True)
    job_url = Column(String(1000), nullable=True)
    salary_min = Column(Float, nullable=True)
    salary_max = Column(Float, nullable=True)
    status = Column(String(50), nullable=False, index=True, default="Interested")
    date_applied = Column(Date, nullable=True, index=True)
    interview_date = Column(Date, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
