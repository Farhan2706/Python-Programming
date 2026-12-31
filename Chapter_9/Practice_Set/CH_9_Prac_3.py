"""Write a program to generate multiplication tables from 2 to 20 and write it to the different
files. Place these files in a folder for a 13-year-old.
"""

def table(n):
    t = ""
    for i in range(1,11):
        t += f"{n} * {i} = {n*i}\n"

    with open(f"table_{n}.txt","w") as f:
        f.write(t)


for i in range(2,4):
    table(i)