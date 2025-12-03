from sqlalchemy.orm import Session
from app.models import Payment, PaymentStatus
from app.schemas import PaymentCreate
import uuid
from typing import Optional

def create_payment(db: Session, payment: PaymentCreate) -> Payment:
    transaction_id = f"TXN-{uuid.uuid4().hex[:12].upper()}"
    db_payment = Payment(
        **payment.dict(),
        transaction_id=transaction_id,
        status=PaymentStatus.PENDING
    )
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def get_payment_by_order(db: Session, order_id: int) -> Optional[Payment]:
    return db.query(Payment).filter(Payment.order_id == order_id).first()

def process_payment(db: Session, payment_id: int) -> Optional[Payment]:
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if payment:
        payment.status = PaymentStatus.COMPLETED
        db.commit()
        db.refresh(payment)
    return payment