from fastapi import FastAPI
from sqlmodel import Session, select

from .models.model import Expense, ExpenseCreate, ExpenseRead
from .database import create_db_and_tables, engine

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/expense/", response_model=ExpenseRead)
def create_expense(expense: ExpenseCreate):
    expense_obj = Expense(**expense.dict())
    with Session(engine) as session:
        session.add(expense_obj)
        session.commit()
        session.refresh(expense_obj)
        return expense_obj

@app.get("/expense/", response_model=list[ExpenseRead])
def read_expenses():
    with Session(engine) as session:
        expenses = session.exec(select(Expense)).all()
        return expenses