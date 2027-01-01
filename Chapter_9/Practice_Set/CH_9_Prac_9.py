# Write a program to find out whether a file is identical and matches the content of another file.

with open("content1.txt","r") as f:
    text1 = f.read()

with open("content2.txt","r") as f:
    text2 = f.read()

if(text1 == text2):
    print("The file is identical.")
else:
    print("The file is not identical.")