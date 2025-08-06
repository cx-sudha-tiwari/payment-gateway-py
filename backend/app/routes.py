from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import Fee
from pydantic import BaseModel
import razorpay
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

# Razorpay client setup
client = razorpay.Client(auth=(os.getenv("RAZORPAY_KEY"), os.getenv("RAZORPAY_SECRET")))

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class FeeRequest(BaseModel):
    student_name: str
    student_class: str
    amount: int

@router.post("/create-order")
def create_order(data: FeeRequest):
    payment = client.order.create({
        "amount": data.amount * 100,
        "currency": "INR",
        "payment_capture": "1"
    })
    return payment

@router.post("/save-fee")
def save_fee(data: FeeRequest, db: Session = Depends(get_db)):
    fee = Fee(
        student_name=data.student_name,
        student_class=data.student_class,
        amount=data.amount,
        payment_status="Paid"
    )
    db.add(fee)
    db.commit()
    db.refresh(fee)
    return {"status": "success", "fee_id": fee.id}

