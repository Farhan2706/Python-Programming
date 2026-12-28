# Break
# Print numbers from 0 to 29.
# Stop the loop when i becomes 15.

for i in range(30):
    if i == 15:
        break

    print(i)

print()

# Continue
# Print numbers from 0 to 19.
# Skip the number 11.

for i in range(20):
    if i == 11:
        continue

    print(i)
