from sqlalchemy.orm import Session
from app.models import Drone, Delivery, DroneStatus, DeliveryStatus
from app.schemas import DroneCreate, DeliveryCreate
from typing import List, Optional
import math

def create_drone(db: Session, drone: DroneCreate) -> Drone:
    db_drone = Drone(**drone.dict())
    db.add(db_drone)
    db.commit()
    db.refresh(db_drone)
    return db_drone

def get_available_drones(db: Session, restaurant_id: int) -> List[Drone]:
    return db.query(Drone).filter(
        Drone.restaurant_id == restaurant_id,
        Drone.status == DroneStatus.STANDBY,
        Drone.battery_level >= 50
    ).all()

def create_delivery(db: Session, delivery: DeliveryCreate) -> Delivery:
    # Calculate estimated time (simple distance calculation)
    distance = math.sqrt(
        (delivery.delivery_latitude - delivery.pickup_latitude)**2 + 
        (delivery.delivery_longitude - delivery.pickup_longitude)**2
    )
    estimated_time = int(distance * 100)  # Simple estimation
    
    db_delivery = Delivery(
        **delivery.dict(),
        estimated_time=estimated_time,
        status=DeliveryStatus.PENDING
    )
    db.add(db_delivery)
    db.commit()
    db.refresh(db_delivery)
    return db_delivery

def assign_drone_to_delivery(db: Session, delivery_id: int, drone_id: int) -> Optional[Delivery]:
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    drone = db.query(Drone).filter(Drone.id == drone_id).first()
    
    if delivery and drone:
        delivery.drone_id = drone_id
        delivery.status = DeliveryStatus.ASSIGNED
        drone.status = DroneStatus.DELIVERING
        db.commit()
        db.refresh(delivery)
    return delivery

def get_delivery_by_order(db: Session, order_id: int) -> Optional[Delivery]:
    return db.query(Delivery).filter(Delivery.order_id == order_id).first()
