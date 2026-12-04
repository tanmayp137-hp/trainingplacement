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