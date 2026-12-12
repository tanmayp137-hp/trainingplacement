from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI

class Student(BaseModel):
    roll_no : int
    name : str
    std : int
    marks:float
    
students = []

#create
@app.post("/students/")
async def create_student(student:Student):
    student_id = len(students)+1
    students.append(student)
    return {"id": student_id, "student": student}

# READ
@app.get("/students/{roll_no}")
async def read_student(roll_no: int):
    for student in students:
        if student.roll_no == roll_no:
            return student

    return {"error": "Student not found"}


