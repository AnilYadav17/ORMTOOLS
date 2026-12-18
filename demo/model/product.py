from database.db_config import Base,engine,sessionlocal
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy  import Integer,String,Numeric

class Product(Base):
    __tablename__= "ProductsKAnnaakaakaaka"
    pid:Mapped[int] =  mapped_column(Integer,primary_key=True,autoincrement=False)
    name:Mapped[str] = mapped_column(String(50))
    price:Mapped[float]=mapped_column(Numeric(10,2))

class Customer(Base):
    __tablename__ = "customer"
    cid:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=False)
    name:Mapped[str] = mapped_column(String(50))
    email:Mapped[str] = mapped_column(String(50))  
    phone:Mapped[str] = mapped_column(String(50))

class Order(Base):
    __tablename__ = "order"
    oid:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=False)
    pid:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=False)
    cid:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=False)
    qty:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=False)