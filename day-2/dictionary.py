# Creating dictionaries
student = {
    "name": "Rishi",
    "age": 20,
    "grade": "A"
}


print(student["name"])     


print(student.get("name")) 

student["number"]=111
student["age"]=21
print(student)
print(student["age"])  
print(student.keys())
print(student.values())
print(student.items())

