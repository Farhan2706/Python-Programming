# Write a program to check whether a student has passed or failed.
# A student needs at least 33% in each subject and 40% overall.

s1 = int(input("Enter marks in Mathematics: "))
s2 = int(input("Enter marks in Physics: "))
s3 = int(input("Enter marks in Chemistry: "))

# Calculate the total percentage.
t_per = ((s1 + s2 + s3) * 100) / 300

# Check Mathematics marks.
if s1 < 33:
    print("Failed in Mathematics.")
else:
    print("Passed in Mathematics.")

# Check Physics marks.
if s2 < 33:
    print("Failed in Physics.")
else:
    print("Passed in Physics.")

# Check Chemistry marks.
if s3 < 33:
    print("Failed in Chemistry.")
else:
    print("Passed in Chemistry.")

# Check both subject-wise and overall passing conditions.
if (s1 >= 33 and s2 >= 33 and s3 >= 33 and t_per >= 40):
    print("Congratulations! You have passed.")
else:
    print("Sorry! You have failed.")

print("Total Percentage:", t_per)