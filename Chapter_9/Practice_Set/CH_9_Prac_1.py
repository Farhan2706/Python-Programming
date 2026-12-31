# Write a program to read the text from a given file ‘poems.txt’ and find out whether it contains the word ‘twinkle’.

f = open("poems.txt","r")
text = f.read()
print(text)

find = text.lower().find("twinkle")

if(find != -1):
    print(f"Yes, The word \'twinkle\' is present at index {find}")
else:
    print("No, The word \'twinkle\' is Not present.")

f.close()

'''with open("poems.txt") as f:
    text = f.read()
    print(text)

    if("twinkle".lower() in text):
        print("Yes. The word \'twinkle\' is present.")
    else:
        print("No, The work \'twinkle\' is not present.")'''


