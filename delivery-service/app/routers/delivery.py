from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas import DroneCreate, DroneResponse, DeliveryCreate, DeliveryResponse
from app import crud

router = APIRouter()

@router.post("/drones", response_model=DroneResponse, status_code=status.HTTP_201_CREATED)
def create_drone(drone: DroneCreate, db: Session = Depends(get_db)):
    return crud.create_drone(db, drone)

@router.get("/drones/available/{restaurant_id}", response_model=List[DroneResponse])
def get_available_drones(restaurant_id: int, db: Session = Depends(get_db)):
    return crud.get_available_drones(db, restaurant_id)

@router.post("/", response_model=DeliveryResponse, status_code=status.HTTP_201_CREATED)
def create_delivery(delivery: DeliveryCreate, db: Session = Depends(get_db)):
    return crud.create_delivery(db, delivery)

@router.post("/{delivery_id}/assign/{drone_id}", response_model=DeliveryResponse)
def assign_drone(delivery_id: int, drone_id: int, db: Session = Depends(get_db)):
    delivery = crud.assign_drone_to_delivery(db, delivery_id, drone_id)
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery or Drone not found")
    return delivery

@router.get("/order/{order_id}", response_model=DeliveryResponse)
def get_delivery_status(order_id: int, db: Session = Depends(get_db)):
    delivery = crud.get_delivery_by_order(db, order_id)
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery not found")
    return delivery