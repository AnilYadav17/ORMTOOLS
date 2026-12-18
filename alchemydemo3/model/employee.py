from sqlalchemy import Boolean, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from db.db_config import Base


class Employee(Base):
    __tablename__ = "employeetest3"

    id: Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True)
    name: Mapped[str] = mapped_column(String(100),nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True,nullable=False)
    salary: Mapped[int] = mapped_column(Integer)
    # age: Mapped[int] = mapped_column(Integer)
    # is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    # description: Mapped[str] = mapped_column(String(255)) 