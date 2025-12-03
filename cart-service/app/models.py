from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class CartItem(Base):
    __tablename__ = "cart_items"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    product_id = Column(Integer, nullable=False)
    quantity = Column(Integer, default=1)
    price = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# cart-service/app/schemas.py
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

class CartItemBase(BaseModel):
    product_id: int
    quantity: int = Field(default=1, ge=1)
    price: float = Field(gt=0)

class CartItemCreate(CartItemBase):
    user_id: int

class CartItemResponse(CartItemBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class CartResponse(BaseModel):
    user_id: int
    items: List[CartItemResponse]
    total: float
