from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CartItemCreate, CartItemResponse, CartResponse
from app import crud

router = APIRouter()

@router.post("/", response_model=CartItemResponse, status_code=status.HTTP_201_CREATED)
def add_item_to_cart(item: CartItemCreate, db: Session = Depends(get_db)):
    return crud.add_to_cart(db, item)

@router.get("/{user_id}", response_model=CartResponse)
def get_user_cart(user_id: int, db: Session = Depends(get_db)):
    items = crud.get_cart_items(db, user_id)
    total = sum(item.price * item.quantity for item in items)
    return {"user_id": user_id, "items": items, "total": total}

@router.put("/{item_id}")
def update_cart_item(item_id: int, quantity: int, db: Session = Depends(get_db)):
    item = crud.update_cart_item(db, item_id, quantity)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_cart_item(item_id: int, db: Session = Depends(get_db)):
    success = crud.remove_from_cart(db, item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")

@router.delete("/clear/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def clear_user_cart(user_id: int, db: Session = Depends(get_db)):
    crud.clear_cart(db, user_id)
