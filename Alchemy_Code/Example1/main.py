from sqlalchemy import text
from database import engine

connection = engine.connect()
print(f"Database Connected successfully")

result = connection.execute(text("select database()")) # select current_date()
print(result.fetchone())
connection.close