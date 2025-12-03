from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import PaymentCreate, PaymentResponse
from app import crud

router = APIRouter()

@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    existing = crud.get_payment_by_order(db, payment.order_id)
    if existing:
        raise HTTPException(status_code=400, detail="Payment already exists for this order")
    return crud.create_payment(db, payment)

@router.get("/order/{order_id}", response_model=PaymentResponse)
def get_payment_by_order(order_id: int, db: Session = Depends(get_db)):
    payment = crud.get_payment_by_order(db, order_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment

@router.post("/{payment_id}/process", response_model=PaymentResponse)
def process_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = crud.process_payment(db, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment