from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum
from typing import Optional

class DroneStatus(str, Enum):
    STANDBY = "standby"
    DELIVERING = "delivering"
    RETURNING = "returning"
    CHARGING = "charging"
    MAINTENANCE = "maintenance"

class DeliveryStatus(str, Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    FAILED = "failed"

class DroneCreate(BaseModel):
    drone_code: str
    restaurant_id: int

class DroneResponse(BaseModel):
    id: int
    drone_code: str
    restaurant_id: int
    battery_level: float
    status: DroneStatus
    current_latitude: Optional[float] = None
    current_longitude: Optional[float] = None
    
    class Config:
        from_attributes = True

class DeliveryCreate(BaseModel):
    order_id: int
    pickup_latitude: float
    pickup_longitude: float
    delivery_latitude: float
    delivery_longitude: float

class DeliveryResponse(BaseModel):
    id: int
    order_id: int
    drone_id: Optional[int] = None
    status: DeliveryStatus
    estimated_time: Optional[int] = None
    created_at: datetime
    
    class Config:
        from_attributes = True