
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Invoice
from app.schemas import InvoiceCreate, InvoiceResponse

router = APIRouter(
    prefix="/invoices",
    tags=["Invoices"]
)


# POST - Create invoice
@router.post("/", response_model=InvoiceResponse, status_code=201)
def create_invoice(
    invoice: InvoiceCreate,
    db: Session = Depends(get_db)
):
    new_invoice = Invoice(**invoice.model_dump())

    try:
        db.add(new_invoice)
        db.commit()
        db.refresh(new_invoice)
        return new_invoice

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Invoice number already exists"
        )


# GET - Retrieve all invoices
@router.get("/", response_model=list[InvoiceResponse])
def get_all_invoices(db: Session = Depends(get_db)):
    invoices = db.query(Invoice).all()
    return invoices
