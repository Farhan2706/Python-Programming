# Write a program to make a copy of a text file “this.txt”.

with open("original.txt","r") as f:
    original = f.read()
print("\nOriginal : ",original)

with open("copy.txt","w") as f:
    f.write(original)

with open("copy.txt","r") as f:
    copy = f.read()
print("\nCopy : ",copy)