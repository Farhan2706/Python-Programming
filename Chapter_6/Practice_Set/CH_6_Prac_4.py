# Write a program to find whether a given username contains less than 10 characters or not.

name = str(input("Enter Name : "))

length = len(name)

if(length < 10):
    print("Less than 10 Characters.")
elif(length == 10):
    print("10 Characters.")
else:
    print("More than 10 Characters.")

print("Total Characters : ",length)