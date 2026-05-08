from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

from core.database import get_db
from inventory.models import InventoryModel

router = APIRouter()

class InventoryItemBase(BaseModel):
    name: str
    sku: str
    quantity: int
    price: float

class InventoryItemCreate(InventoryItemBase):
    pass

class InventoryItem(InventoryItemBase):
    id: int
    class Config:
        from_attributes = True

@router.get("/", response_model=List[InventoryItem])
def get_inventory(db: Session = Depends(get_db)):
    """Retrieve all inventory items."""
    return db.query(InventoryModel).all()

@router.post("/", response_model=InventoryItem)
def create_inventory_item(item: InventoryItemCreate, db: Session = Depends(get_db)):
    """Add a new item to inventory."""
    db_item = InventoryModel(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.put("/{item_id}", response_model=InventoryItem)
def update_inventory_item(item_id: int, updated_item: InventoryItemCreate, db: Session = Depends(get_db)):
    """Update stock or details of an existing item."""
    db_item = db.query(InventoryModel).filter(InventoryModel.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    for key, value in updated_item.model_dump().items():
        setattr(db_item, key, value)
        
    db.commit()
    db.refresh(db_item)
    return db_item
