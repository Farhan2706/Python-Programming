name = "Farhan"
name2 = "  Khalid  "
a = "I like python"

print(name.upper())              # Converts all letters into uppercase
print(name.lower())              # Converts all letters into lowercase
print(name.title())              # Makes the first letter of each word capital
print(name.capitalize())         # Makes only the first letter capital
print(name.swapcase())           # Changes uppercase to lowercase and vice versa
print(name.replace("ha","ma"))   # Replaces "ha" with "ma"
print(name.count("a"))           # Counts how many times "a" appears
print(name.startswith("F"))      # Checks if the string starts with "F"
print(name.endswith("n"))        # Checks if the string ends with "n"
print(name2.strip())             # Removes extra spaces from both sides
print(a.split())                 # Splits the string into a list of words
print(" ".join(a))               # Joins characters with a space between them
print(name.index("h"))           # Returns the position of "h" in the string
