# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names. Assume that the names are unique.

d = {}

n1 = str(input("Enter Name : "))
l1 = str(input("Enter Language : "))
d.update({n1:l1})

n2 = str(input("Enter Name : "))
l2 = str(input("Enter Language : "))
d.update({n2:l2})

n3 = str(input("Enter Name : "))
l3 = str(input("Enter Language : "))
d.update({n3:l3})

n4 = str(input("Enter Name : "))
l4 = str(input("Enter Language : "))
d.update({n4:l4})

print(d.items())