from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base

class Ornament(Base):
    __tablename__ = "ornaments"
    id = Column(Integer, primary_key=True, index=True)
    huid_tag = Column(String(255), nullable=False)
    item_name = Column(String(255), nullable=False)
    purity = Column(String(255), nullable=False)
    net_weight_gm = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class KarigarOrder(Base):
    __tablename__ = "karigar_ledger"
    id = Column(Integer, primary_key=True, index=True)
    voucher_no = Column(String(255), nullable=False)
    karigar_name = Column(String(255), nullable=False)
    fine_gold_issued_gm = Column(Float, nullable=False)
    due_date = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class JewelleryInvoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    invoice_no = Column(String(255), nullable=False)
    customer_name = Column(String(255), nullable=False)
    net_gold_gm = Column(Float, nullable=False)
    grand_total = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class SchemeAccount(Base):
    __tablename__ = "schemes"
    id = Column(Integer, primary_key=True, index=True)
    scheme_no = Column(String(255), nullable=False)
    customer_name = Column(String(255), nullable=False)
    monthly_emi = Column(Float, nullable=False)
    paid_months = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

