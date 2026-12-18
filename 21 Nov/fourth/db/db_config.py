from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

url="mysql+pymysql://root:root@localhost:3306/batch18"
engine=create_engine(url,echo=True)
print("Sqlalchemy engine created")
Sessionlocal = sessionmaker(bind=engine)
print("session factory created")
class Base(DeclarativeBase):
    pass

