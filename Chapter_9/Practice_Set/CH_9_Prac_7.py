# Write a program to find out the line number where python is present from ques 6.


with open("log.txt","r") as f:
    lines = f.readlines()

lineno = 1
for line in lines:
    if("python" in line.lower()):
        word = line.lower().find("python")
        print(f"The word python is present at line number : {lineno} at index : {word}")
        break
    lineno += 1

else:
    print("The word python is not present.")