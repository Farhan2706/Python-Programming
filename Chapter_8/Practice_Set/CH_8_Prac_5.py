"""Write a python function to print first n lines of the following pattern.
***
**
*
"""

def prnt(n):
    for i in range(1,n+1):
        print("*"*(n-i+1),end="")
        print(" "*(i-1),end="")
        print("")

n = int(input("Enter a Number : "))
prnt(n)