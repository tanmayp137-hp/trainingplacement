class employee :
    def __init__(self,name,age ,salary):
        self.name = name
        self.age = age
        self.salary=salary
        
    def display(self) :
        print("Name : " ,self.name)
        print("Age:",self.age)
        print("Salary :",self.salary)
        
class employee_management_system :
    def __init__(self) :
        self.employees = []
        
    def add_employee(self ,name,age ,salary):
        e = employee(name,age,salary)
        self.employees.append(e)
        return True
    
    def find_employee(self, name):
        for employee in self.employees:
            if employee.name == name:
                return employee
    
    def display_employees(self):
        for e in self.employees:
            print(f"Name: {e.name}, Age: {e.age}, Salary: {e.salary}")
            
            
    def main(self):
        system = employee_management_system()
        system.add_employee("tanmay", 20, 80000)
        system.display_employees()
        
        
if __name__ == "__main__":
    obj = employee_management_system()
    obj.main()