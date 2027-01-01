# Write a program to mine a log file and find out whether it contains ‘python’.

with open("log.txt","r") as f:
    text = f.read()

if("python" in text.lower()):
    print("The word Python is present.")
else:
    print("The word Python is Not present.")
    