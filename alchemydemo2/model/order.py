from sqlalchemy import Boolean,String,Numeric,Integer
from sqlalchemy.orm import Mapped,mapped_column
from database.db_config import Base

class Order(Base):
    __tablename__ =  "alchemyorder"
    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    price: Mapped[float] = mapped_column(Numeric(10,2))
    is_perchased: Mapped[bool] = mapped_column(Boolean,default=False)
    