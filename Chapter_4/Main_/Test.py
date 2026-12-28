name = str(input("Enter Name : "))
age = input("Enter age : ")
course = str(input("Enter Course : "))

student = {
    "name": name,
    "age": age,
    "course": course
}

print(student.items())

