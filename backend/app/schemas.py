from typing import Optional
from pydantic import BaseModel, ConfigDict

class OrnamentBase(BaseModel):
    huid_tag: str
    item_name: str
    purity: str
    net_weight_gm: float
    status: str

class OrnamentCreate(OrnamentBase):
    pass

class OrnamentOut(OrnamentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class KarigarOrderBase(BaseModel):
    voucher_no: str
    karigar_name: str
    fine_gold_issued_gm: float
    due_date: str
    status: str

class KarigarOrderCreate(KarigarOrderBase):
    pass

class KarigarOrderOut(KarigarOrderBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class JewelleryInvoiceBase(BaseModel):
    invoice_no: str
    customer_name: str
    net_gold_gm: float
    grand_total: float
    status: str

class JewelleryInvoiceCreate(JewelleryInvoiceBase):
    pass

class JewelleryInvoiceOut(JewelleryInvoiceBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class SchemeAccountBase(BaseModel):
    scheme_no: str
    customer_name: str
    monthly_emi: float
    paid_months: float
    status: str

class SchemeAccountCreate(SchemeAccountBase):
    pass

class SchemeAccountOut(SchemeAccountBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

