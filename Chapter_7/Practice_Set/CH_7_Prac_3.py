# Write a program to print multiplication table of a given number using while loop.

a = int(input("Enter a Number : "))

i = 1
while(i < 11):
    print(f"{a} * {i} = {a*i}")
    i += 1

