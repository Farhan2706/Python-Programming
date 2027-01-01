# Creating a class named employee
class employee:

    # Class attribute (common for all employees)
    company_name = "Google"

    # Constructor with language as a default argument
    def __init__(self, name, salary, language="NULL"):

        # Initializing instance attributes
        self.name = name
        self.salary = salary
        self.language = language

        # Message displayed whenever a new object is created
        print("\nAdding New Database..")

    def greet(self,name):
        print(f"  Welcome {name}")


# Creating Employee 1 object
emp1 = employee("Rahul", 75000, "cpp")

# Displaying Employee 1 details using f-string
print(f"Employee Name : {emp1.name} \nSalary : {emp1.salary} \nLanguage : {emp1.language} \nCompany Name : {emp1.company_name}")
emp1.greet(emp1.name)


# Creating Employee 2 object
emp2 = employee("Junaid", 85000, "Java")

# Displaying Employee 2 details
print(f"Employee Name : {emp2.name} \nSalary : {emp2.salary} \nLanguage : {emp2.language} \nCompany Name : {emp2.company_name}")
emp2.greet(emp2.name)

# Creating Employee 3 object
emp3 = employee("Arjun", 90000, "python")

# Displaying Employee 3 details
print(f"Employee Name : {emp3.name} \nSalary : {emp3.salary} \nLanguage : {emp3.language} \nCompany Name : {emp3.company_name}")
emp3.greet(emp3.name)

# Creating Employee 4 object without providing language
# Default argument "NULL" will automatically be assigned
emp4 = employee("Aman", 105000)

# Displaying Employee 4 details
print(f"Employee Name : {emp4.name} \nSalary : {emp4.salary} \nLanguage : {emp4.language} \nCompany Name : {emp4.company_name}")
emp4.greet(emp4.name)