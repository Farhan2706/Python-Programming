"""f = open("file.txt")  # Opens the file in read mode.

lines = f.readlines()  # Reads all lines and stores them in a list.

print(lines,type(lines))  # Prints the list of lines and its data type.

f.close()  # Closes the file."""



f = open("file.txt")  # Opens the file in read mode.

line1 = f.readline()  # Reads the first line.
print(line1)

line2 = f.readline()  # Reads the second line.
print(line2)

line3 = f.readline()  # Reads the third line.
print(line3)

f.close()  # Closes the file.