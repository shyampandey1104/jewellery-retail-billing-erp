from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app import models
from app.database import Base, SessionLocal, engine, get_db
from app.routers import router
from app.seed import seed_initial_data


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_initial_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="SwarnaERP Jewellery Showroom, Karigar & GST Billing ERP API",
    description="Full-Stack Jewellery ERP — Live Gold Rates, HUID Hallmarked Stock, Karigar Metal Ledger & 3% GST POS",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "jewellery-retail-billing-erp"}


@app.get("/api/dashboard")
def dashboard_summary(db: Session = Depends(get_db)):
    return {
        "service": "SwarnaERP Jewellery Showroom, Karigar & GST Billing ERP",
        "counts": {
            "ornaments": db.query(models.Ornament).count(),
        "karigar_ledger": db.query(models.KarigarOrder).count(),
        "invoices": db.query(models.JewelleryInvoice).count(),
        "schemes": db.query(models.SchemeAccount).count()
        },
    }
