from sqlalchemy import select
from db.db_config import engine,Base,sessionlocal
from model.employee import Employee
from model.department import Department
# Base.metadata.create_all(engine)


# def createdepartment():
#     session=sessionlocal()
#     dept = Department(dept_Name="IT")
#     session.add(dept)
#     session.commit()
#     session.close()
#     print("Department created")
# createdepartment()


def createemployee():
    session=sessionlocal()
    emp = Employee(emp_name="Abhi",emp_email="abhi@gmail.com",emp_salary=50000)
    dept = session.get(Department,1)
    dept.employees.append(emp)
    session.commit()
    session.close()
    print("Employee added to department")
createemployee()


# def getallemployees():
#     session = sessionlocal()
#     stmt = select(Employee)
#     result = session.execute(stmt)
#     employees = result.scalars().all()
#     for emp in employees:
#         print("Employee_ID :",emp.emp_id)
#         print("Employee Name :",emp.emp_name)
#         print("Employee Email :",emp.emp_email)
#         print("Employee Salary :",emp.emp_salary)
#         print("Department_ID :",emp.dept_id)
#         print("Department Name :",emp.department.dept_Name)
#         print()
# getallemployees()



def getallemployees_byid(dept_id):
    session = sessionlocal()
    stmt = select(Employee).where(Employee.dept_id == dept_id)
    result = session.execute(stmt)
    employees = result.scalars().all()
    if employees:
        for emp in employees:
            print("Employee_ID :",emp.emp_id)
            print("Employee Name :",emp.emp_name)
            print("Employee Email :",emp.emp_email)
            print("Employee Salary :",emp.emp_salary)
            print("Department_ID :",emp.dept_id)
            print("Department Name :",emp.department.dept_Name)
            print()
    else:
        print(f"No employees found in department {dept_id}")

getallemployees_byid(1)