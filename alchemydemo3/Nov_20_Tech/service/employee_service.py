from db.db_config import engine,Base,sessionlocal
from model.employee import Employee
from sqlalchemy import select


class EmployeeService:
    def create_table(self):
        Base.metadata.create_all(engine)
        return f"Table Created Successfully"


    def display_all_employees(self):
        # Code to display employee information
        # print("Processing employee information...")
        # d1 = EmployeeDao()
        # employees = d1.get_all_employees()
        # return employees
        session = sessionlocal()
        stmt = select(Employee)
        employees = session.scalars(stmt).all()
        return employees

    
    def add_employee(self, name,email,salary):
        # Code to add a new employee
        # print("service adding new employee...")
        # d1 = EmployeeDao()
        # d1.save_employee(employee)

        # emp = Employee(name=employee.name,email=employee.email,salary=employee.salary)
        # session=sessionlocal()
        # session.add(emp)
        # session.commit()
        # return f"Employee Added Successfully"


        emp = Employee(
            name=name,
            email=email,
            salary=salary
        )
        session = sessionlocal()

        try:
            session.add(emp)
            session.commit()

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()
        
    def search_employee_by_id(self,id):
        # d1 = EmployeeDao()
        # employee = d1.get_emp_by_id(id)
        # return employee
        session = sessionlocal()
        stmt = select(Employee).where(Employee.id == id)
        emp = session.scalar(stmt)
        return emp


    
    # def update_employee_by_id(self,id,name,salary):
    #         # d1 = EmployeeDao()
    #         # rows = d1.update_emp_by_id(id,name,salary)
            # return rows
    
    # def delete_employee_by_id(self,id):
    #     d1 = EmployeeDao()
    #     rows = d1.delete_emp_by_id(id)
    #     return rows