def fact(n):
    if(n == 1 or n == 0):
        return(1)
    factorial = n * fact(n-1)
    return(factorial)

n = int(input("Enter a Number : "))
factorial = fact(n)
print(f"The Factorial of {n} is : {factorial}")