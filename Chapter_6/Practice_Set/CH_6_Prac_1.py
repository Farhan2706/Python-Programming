# Write a program to find the greatest of four numbers entered by the user.

n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))
n3 = int(input("Enter the third number: "))
n4 = int(input("Enter the fourth number: "))

# Check if the first number is greater than all other numbers.
if n1 > n2 and n1 > n3 and n1 > n4:
    print("The greatest number is:", n1)

# Check if the second number is greater than all other numbers.
elif n2 > n1 and n2 > n3 and n2 > n4:
    print("The greatest number is:", n2)

# Check if the third number is greater than all other numbers.
elif n3 > n1 and n3 > n2 and n3 > n4:
    print("The greatest number is:", n3)

# Otherwise, the fourth number is the greatest.
else:
    print("The greatest number is:", n4)