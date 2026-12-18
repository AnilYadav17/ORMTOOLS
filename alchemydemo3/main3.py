from db.db_config import engine,Base,sessionlocal
from model.employee import Employee
from sqlalchemy import select


# ================ 1 ============
# Base.metadata.create_all(engine)
# print("Table Created Successfully")


# ================  2  =========================================
# emp = Employee(name="Anil",email="anil@gmail.com",salary=10000)
# session=sessionlocal()
# session.add(emp)
# session.commit()
# print("Employee Added Successfully")

# emp = Employee(name="Abhi",email="abhi@gmail.com",salary=10000)
# session=sessionlocal()
# session.add(emp)
# session.commit()
# print("Employee Added Successfully")


# ================== 3 =========================================
# session = sessionlocal()
# employees=session.query(Employee).all()
# for emp in employees:
#     print(f"ID {emp.id} Name {emp.name} Email {emp.email} Salary {emp.salary}")
# session.close()
# print("Employee Displayed Successfully")


# ================== 4 =========================================
# emp_id=1
# session=sessionlocal()
# employee=session.query(Employee).filter(Employee.id==emp_id).first()
# if employee:
#     print(f"ID {employee.id} Name {employee.name} Email {employee.email} Salary {employee.salary}")
# else:
#     print(f"Employee with ID {emp_id} not found")
# session.close()
# print("Employee Displayed Successfully")

# email = "ay5741432@gmail.com"
# session=sessionlocal()
# emps=session.query(Employee).filter(Employee.email==email).first()
# if emps:
#     print(f"ID {emps.id} Name {emps.name} Email {emps.email} Salary {emps.salary}")
# else:
#     print(f"Employee with email {email} not found")
# session.close()
# print("Employee Displayed Successfully")


# ====================== 5 =================
# WRTIE A PROGRAM TO UPDATE SALARY TO 1 lAKH
# emp_id=1
# session=sessionlocal()
# employee=session.query(Employee).filter(Employee.id==emp_id).first()
# if employee:
#     employee.salary=100000
#     session.commit()
#     print("Salary Updated Successfully")
# else:
#     print("Employee not found")
# session.close()
# print("Employee Updated Successfully")

# ==================== 6 =================
# Modern SQLAlchemy Select syntax
# session = sessionlocal()
# stmt = select(Employee)
# employees = session.scalars(stmt).all()
# for emp in employees:
#     print(f"ID {emp.id} Name {emp.name} Email {emp.email} Salary {emp.salary}")
# session.close()
# print("Employee Displayed Successfully")

# id = 2
# session = sessionlocal()
# stmt = select(Employee).where(Employee.id==id)
# emp = session.scalars(stmt).first()
# if emp:
#     print(f"ID {emp.id} Name {emp.name} Email {emp.email} Salary {emp.salary}")
# else:
#     print("Employee not found")
# session.close()
# print("Employee Displayed Successfully")


# ================= 7 ==================
# Write  a program to select the employe whoes id is greater than 1, salary is greater than 80000


# session = sessionlocal()
# stmt = select(Employee).where((Employee.id>1) & (Employee.salary>80000))
# employees = session.scalars(stmt).all()
# for emp in employees:
#     print(f"ID {emp.id} Name {emp.name} Email {emp.email} Salary {emp.salary}")
# session.close()
# print("Employee Displayed Successfully")



update_salary = 200000
session = sessionlocal()
stmt = select(Employee).where((Employee.id==1))
emp = session.scalars(stmt).first()
if emp:
    emp.salary=update_salary
    session.commit()
    print("Salary Updated Successfully")
else:
    print("Employee not found")
session.close()
print("Employee Updated Successfully")