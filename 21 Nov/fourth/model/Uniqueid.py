from sqlalchemy import String,Integer,Boolean
from sqlalchemy.orm import Mapped,mapped_column,relationship
from db.db_config import Base

class Unique(Base):
    __tablename__="uniqueid"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    id_name:Mapped[str]=mapped_column(String(100),nullable=False)
    person:Mapped["Person"]=relationship("Person",back_populates="uniq")