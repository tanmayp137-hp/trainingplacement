class course :
    collegeName = "Saraswati"
    def __init__(self , course_name ,number ):
        self.course_name = course_name
        self.Number=number 
        
    def course_details(self) :
        return(f"My course is{course.coursename}in {self.clg}in duration {course.number} ")
#creating an object
my_course =course("Aiml",4)

#access attributes and methods 
print(my_course.course_name)
print(my_course.Number)
print(my_course.course_details)
        
        
    