# Check the type of variable assigned using input() function.
a = input("Enter Input : ")

# b = type(int(a))       >> Typecast into int
# b = type(float(a))     >> Typecast into float
b = type(str(a))        


print("Type : ",b)