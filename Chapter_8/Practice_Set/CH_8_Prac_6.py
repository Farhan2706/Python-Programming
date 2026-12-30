# Write a python function which converts inches to cms.

def in2cm(n):
    conv = n*2.54
    return(conv)

n = int(input("Enter Inches : "))
res = in2cm(n)
print(f"{n} inches is equal to {res} centimeter.")
