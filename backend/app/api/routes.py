from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database.database import get_db
from app.schemas.job_application import (
    JobApplicationCreate, 
    JobApplicationUpdate, 
    JobApplicationResponse, 
    JobApplicationSearch,
    DashboardStats
)
from app.services.job_application_service import JobApplicationService

router = APIRouter()

@router.get("/applications", response_model=List[JobApplicationResponse])
def get_applications(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    query: Optional[str] = None,
    company: Optional[str] = None,
    status: Optional[str] = None,
    location: Optional[str] = None,
    sort_by: str = Query("date_applied", pattern="^(date_applied|company_name|status|created_at)$"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$"),
    db: Session = Depends(get_db)
):
    service = JobApplicationService(db)
    search_params = JobApplicationSearch(
        query=query,
        company=company,
        status=status,
        location=location,
        sort_by=sort_by,
        sort_order=sort_order
    )
    applications = service.get_all_applications(skip=skip, limit=limit, search=search_params)
    return applications

@router.get("/applications/{application_id}", response_model=JobApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    service = JobApplicationService(db)
    application = service.get_application_by_id(application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application

@router.post("/applications", response_model=JobApplicationResponse, status_code=201)
def create_application(application: JobApplicationCreate, db: Session = Depends(get_db)):
    service = JobApplicationService(db)
    return service.create_application(application)

@router.put("/applications/{application_id}", response_model=JobApplicationResponse)
def update_application(
    application_id: int, 
    application: JobApplicationUpdate, 
    db: Session = Depends(get_db)
):
    service = JobApplicationService(db)
    updated_application = service.update_application(application_id, application)
    if not updated_application:
        raise HTTPException(status_code=404, detail="Application not found")
    return updated_application

@router.delete("/applications/{application_id}", status_code=204)
def delete_application(application_id: int, db: Session = Depends(get_db)):
    service = JobApplicationService(db)
    if not service.delete_application(application_id):
        raise HTTPException(status_code=404, detail="Application not found")
    return None

@router.get("/dashboard/stats", response_model=DashboardStats)
def get_dashboard_stats(db: Session = Depends(get_db)):
    service = JobApplicationService(db)
    return service.get_dashboard_stats()

api_router = router
