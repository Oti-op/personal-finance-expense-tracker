from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class ExpenseBase(SQLModel):
    name: str
    amount: float
    category: str
    date: datetime = Field(default_factory=datetime.utcnow)

class Expense(ExpenseBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseRead(ExpenseBase):
    id: Optional[int] = None