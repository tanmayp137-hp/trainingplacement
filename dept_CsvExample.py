import csv 
with open("C:\\Users\\tanma\\OneDrive\\Pictures\\Documents\\Desktop\\pythonclg\\cafemanagement.csv",newline = '') as file:
    data = csv.reader(file , delimiter =',')
    for row in data:
         print(' '.join(row))
 