# write a program using functions to find greatest of three numbers.

def greater(a,b,c):
    if(a > b and a > c):
        return(a)
    if(b > a and b > c):
        return(b)
    else:
        return(c)

a = int(input("Enter 1st Number : "))
b = int(input("Enter 2nd Number : "))
c = int(input("Enter 3rd Number : "))

great = greater(a,b,c)

print(f"{great} is the Greatest Number.")