#area of circleradius 
radius = 3
def area_circle(radius,pi = 3.14):    #p1 is default parameter
    area = pi * radius * radius 
    print("Area of circle is:", area)
    return area

area_circle(radius)

#simple interest formula
principal = 1000
rate = 5
time = 2

def simple_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    print("Simple Interest is:", interest)
    return interest

simple_interest(principal, rate, time) 


#create dictinoray of countries and capitals and print
world ={
    "india" : "New delhi",
     "japan" : "Tokyo",
     "France" : "Paris",
     "nepal" :  "kathmandu",
}

print("Countries")
for keys in world.keys() :
    print(keys)
    
print("Capitals")
for values in world.keys():
    print(values)
    
def Getcapitals(world,country):
    capital= world.get(country)
    print(capital)
Getcapitals(world,"india")

#create a student dic and print stu marks from dict
student_dict ={
    "Tanmay" : "85" ,
    "Santosh" : "08" ,
    "Rohit" : "75"
}
print("Student Name")
for keys in student_dict.keys() :
    print(keys)
    
print("Student Marks")
for values in student_dict.values():
    print(values)