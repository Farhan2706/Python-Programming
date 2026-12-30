a = "Good Morning"

f = open("MyFile.txt","w")  # Opens the file in write mode (creates a new file if it does not exist).

f.write(a)  # Writes the string into the file (overwrites existing content).

f.close()  # Closes the file.