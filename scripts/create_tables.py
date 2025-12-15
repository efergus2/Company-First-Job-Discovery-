# scripts/create_tables.py
from app.db.session import Base, engine
from app.db import models  # ensure this imports Company & Job

print("Creating tables...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")
