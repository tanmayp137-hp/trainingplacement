from pydantic import BaseModel, EmailStr, Field

class student(BaseModel):
    name: str=Field(min_length=3, max_length=30)
    age : float=Field(gt=18,description="Must be greater than Eighteen")
    contact_email: EmailStr
    
student_registration = student(name=input("Enter your name:"), age=19, contact_email=input("Enter your email:asyncExample.py"))
print(student_registration)