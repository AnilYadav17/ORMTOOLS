from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped,mapped_column,relationship
from db.db_config import Base

class Department(Base):
    __tablename__= "department04"
    dept_Id:Mapped[int]=mapped_column(Integer,primary_key=True)
    dept_Name:Mapped[str]=mapped_column(String(100),nullable=False)
    employees:Mapped[list['Employee']]=relationship("Employee",back_populates='department')