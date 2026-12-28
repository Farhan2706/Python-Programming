"""Write a Python program to print the following continuous number pyramid pattern.
       1
      2 3
     4 5 6
   7 8 9 10
"""

n = int(input("Enter a Number : "))

num = 1

for i in range(1,n+1):
    print(" "*(n-i),end="")

    for j in range(1,i+1):
        print(num,end=" ")
        num += 1

    print()