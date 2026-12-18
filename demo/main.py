# from alchemydemo3.Nov_20_Tech.db.db_config import sessionlocal
from model.product import Product,Customer
from database.db_config import Base,engine,sessionlocal

# Base.metadata.create_all(engine)


c1 = Customer(cid=1,name="anil",email="[EMAIL_ADDRESS]",phone="1234567890")
session=sessionlocal()
session.add(c1)
session.commit()
session.close()
# p1 = Product(name="keyboard",price=550.00)
# session=sessionlocal()
# session.add(p1)
# session.commit()
# session.close()


