from model.order import Order
from database.db_config import Base,engine
print("This is our first app!")
Base.metadata.create_all(engine)