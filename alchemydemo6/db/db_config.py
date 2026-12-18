from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

url = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/batch18"

engine = create_engine(url,echo=False)
print("Engine created successfully")

sessionlocal = sessionmaker(engine)
print("Session factory created")

class Base(DeclarativeBase):
    pass
