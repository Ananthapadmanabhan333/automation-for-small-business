from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class Customer(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    status: str = "Lead" # Lead, Active, Churned

class CustomerCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None

crm_db = []
customer_id_counter = 1

@router.get("/", response_model=List[Customer])
def get_customers():
    """Retrieve all CRM customers/leads."""
    return crm_db

@router.post("/", response_model=Customer)
def create_customer(customer: CustomerCreate):
    """Add a new customer to the CRM."""
    global customer_id_counter
    new_customer = Customer(id=customer_id_counter, **customer.model_dump())
    crm_db.append(new_customer)
    customer_id_counter += 1
    return new_customer

@router.patch("/{customer_id}/status", response_model=Customer)
def update_customer_status(customer_id: int, status: str):
    """Update the pipeline status of a customer."""
    for i, customer in enumerate(crm_db):
        if customer.id == customer_id:
            updated = customer.model_copy(update={"status": status})
            crm_db[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Customer not found")
