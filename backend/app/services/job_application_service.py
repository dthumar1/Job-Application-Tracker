from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, asc, func
from typing import List, Optional
from datetime import datetime, date
from app.models.job_application import JobApplication
from app.schemas.job_application import JobApplicationCreate, JobApplicationUpdate, JobApplicationSearch

class JobApplicationService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_applications(
        self, 
        skip: int = 0, 
        limit: int = 100,
        search: Optional[JobApplicationSearch] = None
    ) -> List[JobApplication]:
        query = self.db.query(JobApplication)
        
        if search:
            if search.query:
                query = query.filter(
                    or_(
                        JobApplication.company_name.ilike(f"%{search.query}%"),
                        JobApplication.job_title.ilike(f"%{search.query}%"),
                        JobApplication.notes.ilike(f"%{search.query}%")
                    )
                )
            
            if search.company:
                query = query.filter(JobApplication.company_name.ilike(f"%{search.company}%"))
            
            if search.status:
                query = query.filter(JobApplication.status == search.status)
            
            if search.location:
                query = query.filter(JobApplication.location.ilike(f"%{search.location}%"))
            
            sort_column = getattr(JobApplication, search.sort_by, JobApplication.date_applied)
            if search.sort_order == "desc":
                query = query.order_by(desc(sort_column))
            else:
                query = query.order_by(asc(sort_column))
        
        return query.offset(skip).limit(limit).all()
    
    def get_application_by_id(self, application_id: int) -> Optional[JobApplication]:
        return self.db.query(JobApplication).filter(JobApplication.id == application_id).first()
    
    def create_application(self, application: JobApplicationCreate) -> JobApplication:
        db_application = JobApplication(**application.model_dump())
        self.db.add(db_application)
        self.db.commit()
        self.db.refresh(db_application)
        return db_application
    
    def update_application(
        self, 
        application_id: int, 
        application: JobApplicationUpdate
    ) -> Optional[JobApplication]:
        db_application = self.get_application_by_id(application_id)
        if not db_application:
            return None
        
        update_data = application.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_application, field, value)
        
        self.db.commit()
        self.db.refresh(db_application)
        return db_application
    
    def delete_application(self, application_id: int) -> bool:
        db_application = self.get_application_by_id(application_id)
        if not db_application:
            return False
        
        self.db.delete(db_application)
        self.db.commit()
        return True
    
    def get_dashboard_stats(self) -> dict:
        total = self.db.query(JobApplication).count()
        
        current_month = datetime.now().month
        current_year = datetime.now().year
        applications_this_month = self.db.query(JobApplication).filter(
            and_(
                func.extract('month', JobApplication.date_applied) == current_month,
                func.extract('year', JobApplication.date_applied) == current_year
            )
        ).count()
        
        interviews = self.db.query(JobApplication).filter(
            JobApplication.status.in_(["Interview", "Technical Interview", "Final Interview"])
        ).count()
        
        offers = self.db.query(JobApplication).filter(JobApplication.status == "Offer").count()
        
        rejections = self.db.query(JobApplication).filter(JobApplication.status == "Rejected").count()
        
        status_counts = self.db.query(
            JobApplication.status,
            func.count(JobApplication.id).label('count')
        ).group_by(JobApplication.status).all()
        
        applications_by_status = {status: count for status, count in status_counts}
        
        return {
            "total_applications": total,
            "applications_this_month": applications_this_month,
            "interviews": interviews,
            "offers": offers,
            "rejections": rejections,
            "applications_by_status": applications_by_status
        }
