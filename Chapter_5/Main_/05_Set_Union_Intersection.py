# Creating two sets
s1 = {1, 4, 5, 7}
s2 = {3, 6, 7, 8}

print("Set 1:", s1)
print("Set 2:", s2)

# union() - Combines all unique elements from both sets
union = s1.union(s2)
print("Union:", union)

# intersection() - Returns common elements from both sets
intersection = s1.intersection(s2)
print("Intersection:", intersection)

# issubset() - Checks whether all elements of one set exist in another set
print({1, 4}.issubset(s1))  # True

# issuperset() - Checks whether a set contains all elements of another set
print(s1.issuperset({1, 7}))  # True

# difference() - Returns elements present in s1 but not in s2
print(s1.difference(s2))