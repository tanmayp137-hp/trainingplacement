# a = int(input("Enter number :"))
# b = int(input("Enter number :"))
# c= int(input("Enter number :"))

# if a>b and a>c :
#     print("a is greatest number")
    
# elif(b>a and b>c ):
#     print("b is greatest number")
# else :
#     print("C is greatest number")
    
    # fahreneit to celcius
    
fahreneit =float(int(input("Enter fahreneit :")))
formula = (5/9)*fahreneit -32
print("Celcuis is :" , formula)

#check vowels in a string 

text="Hello World"
vowels = "aeiou"
count = 0
list = []

for i in text.lower():
    if i in vowels :
        count+=1
        list.append(i)
        print(f"There are {count} vowels in the string.")
        print(f" The vowels are :{list}")

#
num_list = [34,45,90,55,80,12]
list = []
for num in num_list :
     if num  % 5 ==0 :
         list.append(num)
         print(num ,"The number is divisible by 5")
         print("Number are ", list)
else:
     print(num ,"Number not divisible by 5")
    
    
# code for leap year
year = int(input("Enter the year :"))

if (year%400 == 0):
    print("Year is leap year")
    
elif(year % 4 ==0 ) :
    print("Year is leap year") 
    
else :
    print("Year is not leap year")

#patterns 

for i in range(1,6) :
    for j in range(i) :
        print(j+1 , end = " ")
    print("\n")
    
# reverse number 
num = 123
rev_num = 0
while(num>0) :
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10
print("Reverse number is :", rev_num)


#PALINDROME NUMBER 

num = int(input("Enter any number with more than 2 digits: "))
temp = num
print(num)
rev_num = 0
while num > 0:
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10
print(f"reversed number is {rev_num}")
if temp == rev_num:
    print(f"{temp} is a palindrome")

#addition number 

num = int((input("Enter number :")))
sum = 0
for i in range (num+1) :
    sum+= i
print("The sum is  :", sum)
    
#largest from the list 

list = [10,20,30,40,50]
largest =list[0]

for num in list :
    if num>largest:
        largest = num 
print("The largest number is :", largest)

# even odd
list = [10,20,30,40,50, 65]
even = []
odd=[]
for num in list :
    if num % 2 == 0 :
        print(num ,"is even number")
        even.append(num)
    else :
        print(num ,"is odd number")
        odd.append(num)
print("Even numbers are :", even)
print("Odd numbers are :", odd)

#function parameter 
def addition(num1 ,num2):
 
    print("The sum is :", sum)
    
addition(10,20)