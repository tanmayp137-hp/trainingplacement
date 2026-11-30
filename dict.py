student_dict ={
    "roll no": 10 ,
    "name": "tanmay",
    "age" : 19,
    
}
print(student_dict)
roll = student_dict["roll no"]
print("roll no :", roll)

roll_get = student_dict.get("roll no")
print("By using get function roll no : ", roll_get )

student_dict["school"] = "Saraswati"
print(student_dict)

all_keys = (student_dict.keys())
print(all_keys)

all_values = (student_dict.values())
print(all_values)