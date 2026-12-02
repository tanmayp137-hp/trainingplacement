class Employee:
    def __init__(self, emp_id, emp_name, salary, dept):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.salary = salary
        self.dept = dept

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Employee Name:", self.emp_name)
        print("Salary:", self.salary)
        print("Department:", self.dept)
        print("-" * 20)


class EmployeeManagementSystem:
    def __init__(self):
        self.employeesList = []

    def add_employee(self, emp_id, emp_name, salary, dept):
        employee = Employee(emp_id, emp_name, salary, dept)
        self.employeesList.append(employee)
        return True

    def display_employees(self):
        if not self.employeesList:
            print("No employee records found.")
            return

        for employee in self.employeesList:
            employee.display()

    def find_employee(self, emp_id):
        for employee in self.employeesList:
            if employee.emp_id == emp_id:
                employee.display()
                return
        print("Employee with ID", emp_id, "not found.")


def main():
    ems = EmployeeManagementSystem()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Find Employee by ID")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            emp_id = input("Enter employee ID: ")
            emp_name = input("Enter employee name: ")
            salary = float(input("Enter salary: "))
            dept = input("Enter department: ")
            ems.add_employee(emp_id, emp_name, salary, dept)
            print("Employee added successfully!")

        elif choice == "2":
            print("\n--- Employee Records ---")
            ems.display_employees()

        elif choice == "3":
            emp_id = input("Enter employee ID to search: ")
            ems.find_employee(emp_id)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()