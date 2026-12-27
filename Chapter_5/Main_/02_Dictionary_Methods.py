student = {
    "name": "Farhan",
    "age": 23,
    "course": "B.Tech",
    "marks": 87
}

print(student)              # Prints the complete dictionary

print(student.keys())       # Returns all keys
print(student.values())     # Returns all values
print(student.items())      # Returns all key-value pairs
print(student.get("name"))  # Returns the value of name

student.update({"marks":73,"age":24})  # Updates marks and age
print(student)

student.pop("age")          # Removes the age key
print(student)

student.popitem()           # Removes the last inserted item
print(student)

student.clear()             # Removes all items from the dictionary
print(student)

print(student.get("Farhan2"))  # Returns None if the key is not found
print(student["Farhan2"])      # Returns an error if the key is not found
