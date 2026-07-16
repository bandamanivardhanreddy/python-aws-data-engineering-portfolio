from fastapi import Depends, FastAPI, HTTPException, status
from mangum import Mangum
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.audit import write_audit_event
from app.db import Base, engine, get_db
from app.models import Customer, Order
from app.schemas import CustomerCreate, CustomerRead, OrderCreate, OrderRead

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Serverless Order API",
    version="1.0.0",
    description="Portfolio API demonstrating Lambda, Aurora/PostgreSQL, DynamoDB, and Python.",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/customers", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)) -> Customer:
    customer = Customer(email=payload.email, full_name=payload.full_name)
    db.add(customer)
    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Customer email already exists") from exc

    write_audit_event("CUSTOMER_CREATED", customer.id, {"email": customer.email})
    return customer


@app.get("/customers/{customer_id}", response_model=CustomerRead)
def get_customer(customer_id: str, db: Session = Depends(get_db)) -> Customer:
    customer = db.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@app.post("/orders", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)) -> Order:
    customer = db.get(Customer, payload.customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    order = Order(customer_id=payload.customer_id, total_amount=payload.total_amount)
    db.add(order)
    db.commit()
    db.refresh(order)

    write_audit_event(
        "ORDER_CREATED",
        order.id,
        {"customer_id": order.customer_id, "total_amount": order.total_amount},
    )
    return order


@app.get("/orders/{order_id}", response_model=OrderRead)
def get_order(order_id: str, db: Session = Depends(get_db)) -> Order:
    order = db.scalar(select(Order).where(Order.id == order_id))
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


handler = Mangum(app)
