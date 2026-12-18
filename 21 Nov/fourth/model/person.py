from db.db_config import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,Numeric,Float,Boolean
from sqlalchemy import ForeignKey

class Person(Base):
    __tablename__="person"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    name:Mapped[str]=mapped_column(String(100),nullable=False)
    uniq_id:Mapped[int]=mapped_column(Integer,ForeignKey("uniqueid.id"))
    uniq:Mapped["Unique"]=relationship("Unique",back_populates="person")