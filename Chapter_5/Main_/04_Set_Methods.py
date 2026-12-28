# Creating a set
# Duplicate values are automatically removed
s = {4, 5, 8, 6, 3, 9, 0, 1, 1, 2, 3, 6, 7, "Farhan"}

print(s)

# add() - Adds one item to the set
s.add(34)
print(s)

# remove() - Removes the specified item
s.remove(9)
print(s)

# pop() - Removes and returns an arbitrary item
s.pop()
print(s)

# update() - Adds multiple items to the set
s.update([10, 20])
print(s)

# len() - Counts the total number of items
print(len(s))

# copy() - Creates a copy of the set
new = s.copy()
print(new)

# clear() - Removes all items from the set
s.clear()
print(s)