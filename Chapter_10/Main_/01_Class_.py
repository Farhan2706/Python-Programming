# Creating a class named employee
class employee:

    # Class attributes (common properties of all employees)
    name = "Hamza"  #This is class attribute
    language = "python"
    salary = 100000


# Creating the first object of employee class
emp1 = employee()

# Changing the name attribute for emp1 object only
emp1.name = "Sahil"  # This is instance attribute         {instance attribute > class attribute}

# Printing details of Employee 1
print(f"Employee 1 Name : {emp1.name}")
print(f"Employee 1 Language : {emp1.language}, Employee 1 Salary : {emp1.salary}")


# Creating the second object of employee class
emp2 = employee()

# Printing details of Employee 2
# emp2 does not have its own name attribute,
# so it automatically accesses the name from the employee class.
print(f"Employee 2 Name : {emp2.name}")  
print(f"Employee 2 Language : {emp2.language}, Employee 2 Salary : {emp2.salary}")

# Object(instance) attribute has higher precedence than class attribute.
# If the object(instance) does not have its own attribute, Python accesses the class attribute.