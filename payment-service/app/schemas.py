from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum
from typing import Optional

class PaymentMethod(str, Enum):
    CASH = "cash"
    CARD = "card"
    MOMO = "momo"
    ZALOPAY = "zalopay"

class PaymentStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"

class PaymentCreate(BaseModel):
    order_id: int
    user_id: int
    amount: float = Field(gt=0)
    payment_method: PaymentMethod

class PaymentResponse(BaseModel):
    id: int
    order_id: int
    user_id: int
    amount: float
    payment_method: PaymentMethod
    status: PaymentStatus
    transaction_id: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True