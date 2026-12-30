f = open("file.txt")
print(f.read())
f.close()

#The same can be written using statement like this : 
with open("file.txt") as f:   #
    print(f.read())      #dont have to explicity close the file => f.close()