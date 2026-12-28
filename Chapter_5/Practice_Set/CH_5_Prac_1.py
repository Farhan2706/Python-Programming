#Write a program to create a dictionary of Hindi words with values as their English translation. Provide user with an option to look it up!

dictionary = {
    "Madad": "Help",
    "Pani": "Water",
    "Khana": "Food",
    "Khush": "Happy",
    "Udas": "Sad"
}

a = str(input("Enter a Word : "))

print("Meaning : ",dictionary[a])
