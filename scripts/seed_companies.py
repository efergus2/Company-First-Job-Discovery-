# scripts/seed_companies.py
from datetime import datetime
from app.db.session import SessionLocal
from app.db.models import Company

def seed_companies(db):
    companies = [
        Company(
            name="Stripe",
            ats_type="greenhouse",
            careers_url="https://boards.greenhouse.io/stripe",
            created_at=datetime.utcnow()
        ),
        Company(
            name="Airbnb",
            ats_type="greenhouse",
            careers_url="https://boards.greenhouse.io/airbnb",
            created_at=datetime.utcnow()
        ),
        Company(
            name="Coinbase",
            ats_type="greenhouse",
            careers_url="https://boards.greenhouse.io/coinbase",
            created_at=datetime.utcnow()
        ),
    ]

    db.add_all(companies)
    db.commit()
    print("Seeded companies successfully!")

if __name__ == "__main__":
    db = SessionLocal()
    seed_companies(db)
    db.close()
