from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped,mapped_column,relationship
from db.db_config import Base
from model.student_course import student_course

class Course(Base):
    __tablename__ = "course06"
    course_id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    course_name:Mapped[str] = mapped_column(String(100),nullable=False)
    course_fee:Mapped[int] = mapped_column(Integer,nullable=False)
    
    # Many-to-Many relationship
    students:Mapped[list["Student"]] = relationship("Student",secondary=student_course,back_populates="courses")
