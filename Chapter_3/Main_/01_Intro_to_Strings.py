name = "Farhan"

print(name[3])       # Prints the character at index 3 (h)
print(name[1:4])     # Prints characters from index 1 to 3 (arh) (4 not included)
print(name[1:5:3])   # Prints characters from index 1 to 4 with a step of 3 (ah)

# Negative Indexing (Accessing characters from right to left)
print(name[-5:-3])   # Prints characters from index -5 to -4 (ar)
print(name[-6:])     # Prints the complete string (Farhan)
print(name[:-3])     # Prints characters from the beginning to index -4 (Far)
print(name[:])       # Prints the complete string (Farhan)
