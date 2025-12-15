from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import Company, Job

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_companies(db: Session = Depends(get_db)):
    return db.query(Company).all()

@router.get("/{company_id}/jobs")
def company_jobs(company_id: str, db: Session = Depends(get_db)):
    return (
        db.query(Job)
        .filter(Job.company_id == company_id, Job.is_active == True)
        .all()
    )
