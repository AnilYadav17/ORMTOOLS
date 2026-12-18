from sqlalchemy import select

from db.db_config import engine,Base
from model.person import Person
from model.Uniqueid import Unique
from db.db_config import Sessionlocal

# Base.metadata.create_all(engine) ## for table creation

'''
def create_person():
    session = Sessionlocal()
    unique = Unique(
            id_name="Aadhaar"
        )
    person = Person(
            name="Harsh",
            uniq=unique
        )
    session.add(person)
    session.commit()
    print("Person created successfully")
    session.close()

create_person()
'''

'''
def getperson():
    session=Sessionlocal()
    person = session.get(Person,1)
    print(person.name)
    print(person.uniq.id)
getperson()
'''

'''
def get_all_persons():
    session = Sessionlocal()

    persons = session.scalars(
        select(Person)
    ).all()

    for person in persons:
        print(person.id, person.name, person.uniq.id_name)

    session.close()

get_all_persons()
'''

def update_person(person_id):
    session = Sessionlocal()

    person = session.get(Person, person_id)

    if person:
        person.name = "Harsh Singh"
        person.uniq.id_name = "PAN"

        session.commit()
        print("Person updated")
    else:
        print("Person not found")

    session.close()


def delete_person(person_id):
    session = Sessionlocal()

    person = session.get(Person, person_id)

    if person:
        session.delete(person)
        session.commit()
        print("Person deleted")
    else:
        print("Person not found")

    session.close()

update_person(1)

delete_person(1)