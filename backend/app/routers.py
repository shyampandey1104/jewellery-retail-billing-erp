from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix='/api', tags=['ERP Modules'])

@router.get('/ornaments', response_model=List[schemas.OrnamentOut])
def list_ornaments(db: Session = Depends(get_db)):
    return db.query(models.Ornament).order_by(models.Ornament.id.desc()).all()

@router.post('/ornaments', response_model=schemas.OrnamentOut, status_code=201)
def create_ornaments(payload: schemas.OrnamentCreate, db: Session = Depends(get_db)):
    item = models.Ornament(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/ornaments/{item_id}', status_code=204)
def delete_ornaments(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Ornament).filter(models.Ornament.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Ornament not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/karigar_ledger', response_model=List[schemas.KarigarOrderOut])
def list_karigar_ledger(db: Session = Depends(get_db)):
    return db.query(models.KarigarOrder).order_by(models.KarigarOrder.id.desc()).all()

@router.post('/karigar_ledger', response_model=schemas.KarigarOrderOut, status_code=201)
def create_karigar_ledger(payload: schemas.KarigarOrderCreate, db: Session = Depends(get_db)):
    item = models.KarigarOrder(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/karigar_ledger/{item_id}', status_code=204)
def delete_karigar_ledger(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.KarigarOrder).filter(models.KarigarOrder.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Karigar Order not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/invoices', response_model=List[schemas.JewelleryInvoiceOut])
def list_invoices(db: Session = Depends(get_db)):
    return db.query(models.JewelleryInvoice).order_by(models.JewelleryInvoice.id.desc()).all()

@router.post('/invoices', response_model=schemas.JewelleryInvoiceOut, status_code=201)
def create_invoices(payload: schemas.JewelleryInvoiceCreate, db: Session = Depends(get_db)):
    item = models.JewelleryInvoice(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/invoices/{item_id}', status_code=204)
def delete_invoices(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.JewelleryInvoice).filter(models.JewelleryInvoice.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Jewellery Invoice not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/schemes', response_model=List[schemas.SchemeAccountOut])
def list_schemes(db: Session = Depends(get_db)):
    return db.query(models.SchemeAccount).order_by(models.SchemeAccount.id.desc()).all()

@router.post('/schemes', response_model=schemas.SchemeAccountOut, status_code=201)
def create_schemes(payload: schemas.SchemeAccountCreate, db: Session = Depends(get_db)):
    item = models.SchemeAccount(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/schemes/{item_id}', status_code=204)
def delete_schemes(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.SchemeAccount).filter(models.SchemeAccount.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Scheme Account not found')
    db.delete(item)
    db.commit()
    return None

