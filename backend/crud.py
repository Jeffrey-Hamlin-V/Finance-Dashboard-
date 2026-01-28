from sqlalchemy.orm import Session
from backend.models import User, Statement
from backend.schemas import UserCreate, StatementCreate

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def get_user_by_id(db: Session, userid: int):
    return db.query(User).filter(User.userid == userid).first()

def create_user(db: Session, user: UserCreate):
    db_user = User(username=user.username, password=user.password, name=user.name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_statement(db: Session, statement: StatementCreate, userid: int):
    db_statement = Statement(userid=userid, description=statement.description, amount=statement.amount, category=statement.category, day=statement.day, time=statement.time)
    db.add(db_statement)
    db.commit()
    db.refresh(db_statement)
    return db_statement

def get_user_statements(db: Session, userid: int):
    return db.query(Statement).filter(Statement.userid == userid).all()

def get_statements_by_month(db: Session, userid: int, year: int, month: int):
    from datetime import date
    statements = db.query(Statement).filter(Statement.userid == userid, Statement.day >= date(year, month, 1))
    return [s for s in statements if s.day.year == year and s.day.month == month]
