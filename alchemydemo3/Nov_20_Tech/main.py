from model.employee import Employee
from service.employee_service import EmployeeService



def display_employees():
    service = EmployeeService()
    employees = service.display_all_employees()
    print("\n--- EMPLOYEE LIST ---")
    if not employees:
        print("No employee records found.")
    else:
        for emp in employees:
            print(f"ID: {emp.id:<6} | Name: {emp.name:<20} | Salary: ₹{emp.salary:,.2f}")
    print("---------------------")


def add_employee():
    service = EmployeeService()
    try:
        name = input("Enter Employee Name: ").strip()
        email = input("Enter Email ID: ").strip()
        salary = float(input("Enter Employee Salary: "))
        if not name:
            print("Name cannot be empty.")
            return
        service.add_employee(name, email, salary)
        print("Employee Added Successfully")
    except ValueError:
        print("Invalid input. Please enter valid numeric values for ID and Salary.")
    except Exception as e:
        print(f"Failed to add employee: {e}")

def search_employee():
    service = EmployeeService()
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        emp = service.search_employee_by_id(emp_id)
        if emp is None:
            print(f"Employee with ID {emp_id} not found.")
        else:
            print(f"Found Employee -> ID: {emp.id}, Name: {emp.name}, Salary: ₹{emp.salary:,.2f}")
    except ValueError:
        print("[Error] Please enter a valid numeric ID.")
    except Exception as e:
        print(f"[Error] Search failed: {e}")


def update_employee():
    service = EmployeeService()
    try:
        emp_id = int(input("Enter Employee ID to update: "))
        name = input("Enter New Name: ").strip()
        salary = float(input("Enter New Salary: "))
        rows = service.update_employee_by_id(emp_id, name, salary)
        if rows == 0:
            print(f"No employee found with ID {emp_id}.")
        else:
            print("Employee data updated successfully.")
    except ValueError:
        print("[Error] Invalid input. Please enter valid numeric values for ID and Salary.")
    except Exception as e:
        print(f"[Error] Update failed: {e}")


def delete_employee():
    service = EmployeeService()
    try:
        emp_id = int(input("Enter Employee ID to delete: "))
        rows = service.delete_employee_by_id(emp_id)
        if rows == 0:
            print(f"No employee found with ID {emp_id}.")
        else:
            print("Employee deleted successfully.")
    except ValueError:
        print("[Error] Please enter a valid numeric ID.")
    except Exception as e:
        print(f"[Error] Delete failed: {e}")


def create_table():
    service = EmployeeService()
    service.create_table()
    print(f"Employee Table Created Successfully")


# -------------------------------------------------------------
# QUICK DEMO
# -------------------------------------------------------------

def run_quick_demo():
    print("\n" + "=" * 50)
    print(" 🚀 RUNNING QUICK DEMO (DISPLAY ALL DATA)")
    print("=" * 50)
    display_employees()
    print("=" * 50 + "\n")


# -------------------------------------------------------------
# SUB-MENUS
# -------------------------------------------------------------

def employee_menu():
    while True:
        print("\n--- Employee Management ---")
        print("1. View All Employees")
        print("2. Add Employee")
        print("3. Search Employee by ID")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Create Employee Table")
        print("0. Back to Main Menu")
        choice = input("Enter choice (0-6): ").strip()

        if choice == '1':
            display_employees()
        elif choice == '2':
            add_employee()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            update_employee()
        elif choice == '5':
            delete_employee()
        elif choice == '6':
            create_table()
        elif choice == '0':
            break
        else:
            print("Invalid choice, please select between 0 and 5.")


# -------------------------------------------------------------
# MAIN APPLICATION LOOP
# -------------------------------------------------------------

def main():
    print("\n" + "=" * 55)
    print("   🏢 LAYERED ARCHITECTURE MANAGEMENT SYSTEM (SQLAlchemy)")
    print("=" * 55)
    while True:
        print("\nMain Menu:")
        print("1. Employee Management")
        print("2. Quick Demo (View All Records)")
        print("0. Exit")
        choice = input("Enter your choice (0-3): ").strip()

        if choice == '1':
            employee_menu()
        elif choice == '2':
            run_quick_demo()
        elif choice == '0':
            print("\nThank you for using the Layered Architecture System. Goodbye!\n")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, or 0.")



main()