a = ("Apple",5,3.245,True,"Orange",654,False,5,"Rohan")
b = ("Banana",0,5,False,5.45)
c = (3,4,6,8,5,8,9,0,2,1)

count = a.count(5)       # Counts how many times 5 appears in tuple a
print(count)

index = a.index("Orange")  # Returns the index of Orange
print(index)

print(len(a))            # Returns the total number of elements in tuple a

print(a[2])              # Prints the element at index 2

concat = a + b           # Joins two tuples into one tuple
print(concat)

repeat = c * 3           # Repeats tuple c three times
print(repeat)

print(3 in c)            # Checks if 3 exists in tuple c
print(10 in c)           # Checks if 10 exists in tuple c