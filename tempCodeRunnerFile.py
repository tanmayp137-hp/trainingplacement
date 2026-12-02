class student:
    def __init__(self, name, roll_no, marks):
         self.name = name
         self.roll_no = roll_no
         self.marks = marks

    def display(self):
         print("name:",self.name)
         print("roll number:",self.roll_no)
         print("marks:",self.marks)

class student_management_system:
    def __init__(self):
        self.students = []

    def add_student(self, name, roll_no, marks):
        student = student(name,roll_no, marks)
        self.students.append(student)
        return True
    
    def display_students(self):
        for student in self.students:
            print(f"Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
    
    def main():
             system = student_management_system()
             system.add_student("sawari", 20, "80")
             system.display_students()
             
    if __name__ == "__main__":
     main()