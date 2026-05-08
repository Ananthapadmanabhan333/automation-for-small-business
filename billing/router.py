from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime

router = APIRouter()

class Invoice(BaseModel):
    id: int
    customer_id: int
    amount: float
    status: str # Pending, Paid, Overdue
    created_at: datetime

class InvoiceCreate(BaseModel):
    customer_id: int
    amount: float

billing_db = []
invoice_id_counter = 1

@router.get("/", response_model=List[Invoice])
def get_invoices():
    """Retrieve all billing invoices."""
    return billing_db

@router.post("/", response_model=Invoice)
def create_invoice(invoice: InvoiceCreate):
    """Generate a new invoice for a customer."""
    global invoice_id_counter
    new_invoice = Invoice(
        id=invoice_id_counter, 
        status="Pending", 
        created_at=datetime.utcnow(), 
        **invoice.model_dump()
    )
    billing_db.append(new_invoice)
    invoice_id_counter += 1
    return new_invoice

@router.post("/{invoice_id}/pay", response_model=Invoice)
def pay_invoice(invoice_id: int):
    """Mark an invoice as paid."""
    for i, invoice in enumerate(billing_db):
        if invoice.id == invoice_id:
            updated = invoice.model_copy(update={"status": "Paid"})
            billing_db[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Invoice not found")
