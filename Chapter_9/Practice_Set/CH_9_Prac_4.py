'''A file contains a word “Donkey” multiple times. You need to write a program which replaces this word with ##### by updating the same file.'''

with open("donkey.txt","r") as f:
    text = f.read()
print("\nBefore : \n",text)

if("donkey" in text):
    text = text.replace("donkey","######")

with open("donkey.txt","w") as f:
    f.write(text)
print("\nAfter : \n",text)
    









'''import re

with open("donkey.txt","r") as f:
    text = f.read()

text = re.sub("donkey","#####",text,flags=re.IGNORECASE)

with open("donkey.txt","w") as f:
    f.write(text)
'''