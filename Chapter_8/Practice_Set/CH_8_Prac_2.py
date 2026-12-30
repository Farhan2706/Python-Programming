# Write a python program using function to convert Celsius to Fahrenheit.

def C_to_F(c):
    f = (c * 9/5) + 32
    return(f)

c = float(input("Enter Celsius : "))
res = C_to_F(c)
print("Fahrenheit : ",res)