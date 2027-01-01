# Creating a class named employee
class employee:

    # Class attribute (common for all employees)
    company = "Google"

    # Constructor to initialize employee details
    def __init__(self, name, salary):

        # Initializing instance attributes
        self.name = name
        self.salary = salary

    # Instance method to greet an employee
    def greet(self, name):
        print(f"Welcome {name}")


# Creating an object of employee class
emp1 = employee("Farhan", 95000)

# Displaying employee details
print(f"Employee Name : {emp1.name}\nSalary : {emp1.salary}\nCompany : {emp1.company}")

# Calling greet() method using emp1 object
emp1.greet(emp1.name)