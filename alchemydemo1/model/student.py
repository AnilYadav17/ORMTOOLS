from sqlalchemy import Boolean, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from db.db_config import Base

print("student Model")

class Student(Base):
    __tablename__ = "alchemystudent"
    id = mapped_column(Integer,primary_key=True)
    name = mapped_column(String(100))
    age = mapped_column(Integer) 