# Repeat program 4 for a list of such words to be censored.

import re

cenwords = ["Bad","Donkey","Mad","Dog"]
with open("censor.txt","r") as f:
    text = f.read()
print("\nBefore : \n",text)

for i in cenwords:
    text = re.sub(i,"#"*len(i),text,flags=re.IGNORECASE)

with open("censor.txt","w") as f:
    f.write(text)
print("\nAfter : \n",text)