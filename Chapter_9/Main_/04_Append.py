a = "Have a Nice Day "

f = open("MyFile.txt","a")  # Opens the file in append mode (adds new content at the end without deleting existing content).

f.write(a)  # Writes the string into the file.

f.close()  # Closes the file.