from pydantic import BaseModel
from typing import List, Optional
from datetime import date, time, datetime

class UserCreate(BaseModel):
    username: str
    password: str
    name: str = ""

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    userid: int
    username: str
    name: str

class StatementCreate(BaseModel):
    description: str
    amount: float
    category: str
    day: date
    time: Optional[time] = None

class StatementOut(BaseModel):
    id: int
    userid: int
    description: str
    amount: float
    category: str
    day: date
    time: Optional[time] = None
