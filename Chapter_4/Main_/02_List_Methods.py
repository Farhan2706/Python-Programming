list = ["Apple","Orange",5,False,"Rohan",3.14,True,"Banana"]

num = [4,6,1,3,7,9,5,9,0,2]

print("Original List : ",list)  # Prints the original list

list.append("Sahil")            # Adds Sahil at the end of the list
print("Appended List : ",list)

print("Original : ",num)        # Prints the original number list

num.append(13)                  # Adds 13 at the end
print("Appended : ",num)

num.insert(0,11)                # Inserts 11 at index 0
print(num)

num.extend([10,15])             # Adds multiple elements at the end
print(num)

num.remove(13)                  # Removes the value 13
print(num)

num.pop(1)                      # Removes the element at index 1
print(num)

num.count(9)                    # Counts how many times 9 appears
print(num.count(9))

num.sort()                      # Sorts the list in ascending order
print(num)

num.sort(reverse=True)          # Sorts the list in descending order
print(num)

num.clear()                     # Removes all elements from the list
print(num)

print(len(num))                 # Returns the total number of elements
print(max(num))                 # Returns the largest element
print(min(num))                 # Returns the smallest element
print(sum(num))                 # Returns the sum of all elements
print(sorted(num))              # Returns a new sorted list