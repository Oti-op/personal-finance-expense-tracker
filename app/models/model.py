from sqlmodel import Session, SQLModel, create_engine, select, Field
from typing import Optional, List
from datetime import datetime

class Expense(SQLModel, table=True):
    name: str
    amount: float
    category: str
    date: datetime = Field(default_factory=datetime.utcnow)
    id: Optional[int] = Field(default=None, primary_key=True)

class readExpense(Expense):
    id: Optional[int] = None

class createExpense(Expense):
    pass