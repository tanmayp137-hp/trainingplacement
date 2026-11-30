student = {
    "name" : "Rahul",
    "age" : 20,
    "Branch" : "Computer Engineering"
}

print(student)

print("Student age: ", student["age"])


products = {
    "Laptop": 50000 ,
    "Mouse" : 500,
    "Keyboard" : 1000
}

print("Mouse price" ,products["Mouse"])

products["Keyboard"]=1200

print("Updated products :" ,products)


def calculate_grade(marks): 
    if marks>=90 :
        return "A"
    elif marks>=75 :
        return "B"
    elif marks >=50 :
        return "C"
    else :
        return "F" 
    
    marks = int(input("Enter marks :"))
    
    grade = calculate_grade(marks)
    
    print("Your Grade is  :",grade)

