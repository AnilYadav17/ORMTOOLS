from db.db_config import Base, engine
from model.employee import Employee
from model.student import Student
print("Welcome to our first app")
Base.metadata.create_all(engine)
print("Database connection established and tables created successfully")

