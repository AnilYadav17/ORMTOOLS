from sqlalchemy import Table,Column,Integer,ForeignKey
from db.db_config import Base

# Association Table for Many-to-Many relationship between Student and Course
student_course = Table(
    "student_course06",
    Base.metadata,
    Column("student_id",Integer,ForeignKey("student06.student_id"),primary_key=True),
    Column("course_id",Integer,ForeignKey("course06.course_id"),primary_key=True)
)
