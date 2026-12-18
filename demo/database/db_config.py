# from  sqlalchemy import create_engine,Integer,String,Float,select
# from sqlalchemy.orm import DeclarativeBase,sessionmaker,Mapped,mapped_column

# DATABASE_URL = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/batch18"

# engine = create_engine(DATABASE_URL)
# Sessionlocal = sessionmaker(bind=engine)

# class Base(DeclarativeBase):
#     pass

# # class Products(Base):
# #     __tablename__ = 'Products'
# #     id = mapped_column(Integer, primary_key=True)
# #     name = mapped_column(String(25))
# #     price = mapped_column(Float)
# #     stock = mapped_column(Integer)

# # create tables
# #Base.metadata.create_all(engine)    
# session = Sessionlocal()

# # def addProducts():
# #     product = Products(id=1,name="" , price=10.5, stock=10)
# #     session.add(product)
# #     session.commit()

# # addProducts()
# # print("Record Added")


# # def showProducts():
# #     with Sessionlocal() as session:
# #         result = session.scalars(select(Products)).all()
# #         for i in result:
# #             print("Id:", i.id)
# #             print("Name:", i.name)
# #             print("Price:", i.price)
# #             print("Stock:", i.stock)

# # showProducts()


















from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

url = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/batch18"

engine = create_engine(url)

sessionlocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

