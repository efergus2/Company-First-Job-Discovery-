from sqlalchemy.orm import Session
from app.db.models import Job
from datetime import datetime

def upsert_jobs(db: Session, company_id: str, jobs: list[dict]):
    # Mark existing jobs inactive
    db.query(Job).filter(Job.company_id == company_id).update(
        {"is_active": False}
    )

    for job in jobs:
        existing = (
            db.query(Job)
            .filter(
                Job.company_id == company_id,
                Job.apply_url == job["absolute_url"]
            )
            .first()
        )

        if existing:
            existing.is_active = True
            existing.updated_at = datetime.utcnow()
        else:
            db.add(Job(
                company_id=company_id,
                title=job["title"],
                location=job["location"]["name"],
                apply_url=job["absolute_url"],
                is_active=True
            ))

    db.commit()
