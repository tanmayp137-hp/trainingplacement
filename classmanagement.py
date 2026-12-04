
class student:
    def __init__(self, name, roll_no, marks):
         self.name = name
         self.roll_no = roll_no
         self.marks = marks

    def display(self):
         print("name:", self.name)
         print("roll number:", self.roll_no)
         print("marks:", self.marks)


class student_management_system:
    def __init__(self):
        self.students = []

    def add_student(self, name, roll_no, marks):
        s = student(name, roll_no, marks)
        self.students.append(s)
        return True
    
    def find_student(self, roll_no):
        
        for student in self.students:
            if student.roll_no == roll_no:
                return student

    def display_students(self):
        for s in self.students:
            print(f"Name: {s.name}, Roll No: {s.roll_no}, Marks: {s.marks}")

    def main(self):
        system = student_management_system()
        system.add_student("tanmay", 20, 80)
        system.display_students()


if __name__ == "__main__":
    obj = student_management_system()
    obj.main()
