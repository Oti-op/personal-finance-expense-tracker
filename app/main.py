from fastapi import FastAPI
from sqlmodel import Session, select

from .models.model import createExpense, readExpense
from .database import create_db_and_tables, engine

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/expense/", response_model = readExpense)
def create_expense(expense: createExpense):
    expenselist = []
    with Session(engine) as session:
        session.add(expenselist)
        session.commit()
        session.refresh(expenselist)
        return expenselist
    
@app.get("/expense/", response_model = list[readExpense])
def read_expenses():
    with Session(engine) as session:
        expenses = session.exec(select(createExpense)).all()
        return expenses