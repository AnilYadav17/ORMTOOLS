from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

url = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/batch18"

engine = create_engine(url,echo=True)
print("Engine created successfully")

Session = sessionmaker(bind=engine)
print("Session factory created")

class Base(DeclarativeBase):
    pass