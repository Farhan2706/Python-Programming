# Write a program to wipe out the content of a file using python.

with open("wipe.txt","w") as f:

    f.write("")

with open("wipe.txt","r") as f:
    text = f.read()
    print(text)