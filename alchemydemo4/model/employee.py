from sqlalchemy import Integer,String,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,relationship
from db.db_config import Base


class Employee(Base):
    __tablename__="employee04"
    emp_id:Mapped[int]=mapped_column(Integer,primary_key=True)
    emp_name:Mapped[str]=mapped_column(String(100),nullable=False)
    emp_email:Mapped[str]=mapped_column(String(100),unique=True,nullable=False)
    emp_salary:Mapped[int]=mapped_column(Integer,nullable=False)
    dept_id:Mapped[int]=mapped_column(Integer,ForeignKey("department04.dept_Id"))
    department:Mapped["Department"]=relationship("Department",back_populates="employees")