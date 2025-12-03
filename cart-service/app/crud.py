from sqlalchemy.orm import Session
from app.models import CartItem
from app.schemas import CartItemCreate
from typing import List

def get_cart_items(db: Session, user_id: int) -> List[CartItem]:
    return db.query(CartItem).filter(CartItem.user_id == user_id).all()

def add_to_cart(db: Session, item: CartItemCreate) -> CartItem:
    # Check if item already exists
    existing = db.query(CartItem).filter(
        CartItem.user_id == item.user_id,
        CartItem.product_id == item.product_id
    ).first()
    
    if existing:
        existing.quantity += item.quantity
        db.commit()
        db.refresh(existing)
        return existing
    
    db_item = CartItem(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_cart_item(db: Session, item_id: int, quantity: int) -> CartItem:
    item = db.query(CartItem).filter(CartItem.id == item_id).first()
    if item:
        item.quantity = quantity
        db.commit()
        db.refresh(item)
    return item

def remove_from_cart(db: Session, item_id: int) -> bool:
    item = db.query(CartItem).filter(CartItem.id == item_id).first()
    if item:
        db.delete(item)
        db.commit()
        return True
    return False

def clear_cart(db: Session, user_id: int):
    db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()
