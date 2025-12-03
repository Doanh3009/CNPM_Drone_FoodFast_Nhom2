from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum

class DroneStatus(str, enum.Enum):
    STANDBY = "standby"
    DELIVERING = "delivering"
    RETURNING = "returning"
    CHARGING = "charging"
    MAINTENANCE = "maintenance"

class DeliveryStatus(str, enum.Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    FAILED = "failed"

class Drone(Base):
    __tablename__ = "drones"
    
    id = Column(Integer, primary_key=True, index=True)
    drone_code = Column(String(50), unique=True, nullable=False)
    restaurant_id = Column(Integer, nullable=False)
    battery_level = Column(Float, default=100.0)
    status = Column(Enum(DroneStatus), default=DroneStatus.STANDBY)
    current_latitude = Column(Float)
    current_longitude = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Delivery(Base):
    __tablename__ = "deliveries"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, unique=True, nullable=False)
    drone_id = Column(Integer)
    status = Column(Enum(DeliveryStatus), default=DeliveryStatus.PENDING)
    pickup_latitude = Column(Float)
    pickup_longitude = Column(Float)
    delivery_latitude = Column(Float)
    delivery_longitude = Column(Float)
    estimated_time = Column(Integer)  # minutes
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True))
