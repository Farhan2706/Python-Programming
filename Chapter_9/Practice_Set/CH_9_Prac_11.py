# Write a python program to rename a file to “renamed_by_python.txt”.

with open("rename.txt","r") as f:
    text = f.read()

with open("renamed_by_python.txt","w") as f:
    f.write(text)
