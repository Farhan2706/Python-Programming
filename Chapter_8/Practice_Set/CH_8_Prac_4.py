# Write a recursive function to calculate the sum of first n natural numbers.

def sumofN(n):
    if(n == 1):
        return(1)
    sum = n + sumofN(n-1)
    return(sum)

n = int(input("Enter a Number : "))
sum = sumofN(n)
print(f"The Sum of first {n} natural Number is : {sum}")