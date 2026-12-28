# Taking age as input from the user
age = int(input("Enter your age: "))

# Checking eligibility based on age
if age >= 18:
    print("You are eligible to vote.")

elif age <= 0:
    print("Invalid age. Please enter a valid age.")

else:
    print("You are not eligible to vote because you are underage.")