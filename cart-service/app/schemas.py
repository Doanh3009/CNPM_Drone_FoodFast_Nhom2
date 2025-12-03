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