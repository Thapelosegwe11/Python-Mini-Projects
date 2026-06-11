# 1&2.create an empty dict called dog

dog = {
"name": "Rex",
"color": "Brown",
"breed": "Labrador",
"legs": 4,
"age":  5
}
# 3. create a student dict

student = {}
student["first_name"] = "Thapelo" 
student["last_name"] = "Segwe"
student["gender"] = "male"
student["age"] = 28
student["marital_status"] = "single"
student["skills"] = ["Python", "Java", "Sql"]
student["country"] = "south africa"
student["city"] = "jozi"
student["address"] = "Rosebank"


# 4.get the length of the student dictionary

a = len(student)

print(a)

# 5.get the value of skills and check data type

b = student["skills"]
print(type(b))

# 6.modify the skills value one or two skills
student["skills"].append("Git")
student["skills"].append("Postman")
student["skills"].sort()

print(student)

# 7.get dictionary keys as a list

c = student.keys()

print(c)

# 8.Get the dictionary values as a list

d = student.values()

print(d)

# 9.Change the dictionary to a list of tuples using _items()_ method

e = student.items()

print(e)

# 10. Delete one of the items in the dictionary

f = student.pop("city")

print(f)


# 11. Delete one of the dictionaries

