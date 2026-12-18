from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped,mapped_column,relationship
from db.db_config import Base
from model.student_course import student_course

class Student(Base):
    __tablename__ = "student06"
    student_id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    student_name:Mapped[str] = mapped_column(String(100),nullable=False)
    student_email:Mapped[str] = mapped_column(String(100),unique=True,nullable=False)
    
    # Many-to-Many relationship
    courses:Mapped[list["Course"]] = relationship("Course",secondary=student_course,back_populates="students")
