from sqlalchemy.orm import Session
from app.models import Order, OrderStatus
from app.schemas import OrderCreate
import json
from typing import List, Optional

def create_order(db: Session, order: OrderCreate) -> Order:
    total = sum(item.price * item.quantity for item in order.items)
    order_items_json = json.dumps([item.dict() for item in order.items])
    
    db_order = Order(
        user_id=order.user_id,
        restaurant_id=order.restaurant_id,
        total_amount=total,
        delivery_address=order.delivery_address,
        order_items=order_items_json,
        status=OrderStatus.PENDING
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_order_by_id(db: Session, order_id: int) -> Optional[Order]:
    return db.query(Order).filter(Order.id == order_id).first()

def get_orders_by_user(db: Session, user_id: int) -> List[Order]:
    return db.query(Order).filter(Order.user_id == user_id).all()

def get_orders_by_restaurant(db: Session, restaurant_id: int) -> List[Order]:
    return db.query(Order).filter(Order.restaurant_id == restaurant_id).all()

def update_order_status(db: Session, order_id: int, status: OrderStatus) -> Optional[Order]:
    order = get_order_by_id(db, order_id)
    if order:
        order.status = status
        db.commit()
        db.refresh(order)
    return order

def get_all_orders(db: Session, skip: int = 0, limit: int = 100) -> List[Order]:
    return db.query(Order).offset(skip).limit(limit).all()