# Write a program to calculate the factorial of a number using a for loop.

n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")

else:
    product = 1

    for i in range(1, n + 1):
        product *= i

    print("Factorial of the given number is:", product)