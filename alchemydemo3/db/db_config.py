from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

url = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/batch18"

engine = create_engine(url, echo=False)
print("Engine created successfully")
sessionlocal = sessionmaker(bind=engine)
print("Session Factory Created")


# Base class for all models
class Base(DeclarativeBase):
    pass
