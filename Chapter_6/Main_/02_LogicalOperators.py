# Check whether the age is between 18 and 35 (inclusive). {AND}

age = int(input("Enter your age: "))

# Both conditions must be True.
if age >= 18 and age <= 35:
    print("You are eligible.")

else:
    print("You are not eligible.")



# Check whether the given day is a weekend or a working day.  {OR}

day = input("Enter the day: ")

# If the day is Saturday or Sunday, it is a weekend.
if day == "saturday" or day == "sunday":
    print("It is a weekend.")

else:
    print("It is a working day.")