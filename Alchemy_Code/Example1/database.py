from sqlalchemy import create_engine

url = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/batch18"

engine = create_engine(url, echo=False)

print("SQLAlchemy connection established successfully")

