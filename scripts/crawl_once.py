from app.db.session import SessionLocal
from app.db.models import Company
from app.ingest.greenhouse import fetch_greenhouse_jobs
from app.services.job_service import upsert_jobs

db = SessionLocal()

companies = db.query(Company).all()

for company in companies:
    jobs = fetch_greenhouse_jobs(company.careers_url)
    upsert_jobs(db, company.id, jobs)
    print(f"Crawled {company.name}: {len(jobs)} jobs")

db.close()
