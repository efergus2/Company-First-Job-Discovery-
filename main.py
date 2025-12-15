from fastapi import FastAPI
from app.api.companies import router as company_router

app = FastAPI(title="Company-First Job Discovery")

app.include_router(company_router, prefix="/companies")

@app.get("/health")
def health():
    return {"status": "ok"}
