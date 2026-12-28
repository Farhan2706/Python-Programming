#  Write a program which finds out whether a given name is present in a list or not.

list = ["apple","chair","orange","banana","plate","guava"]

a = str(input("Enter : "))

if(a in list):
    print(a,"is Present in List.")
else:
    print(a,"is Not present in List.")