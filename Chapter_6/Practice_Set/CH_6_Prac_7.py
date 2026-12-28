# Write a program to check whether a given post is talking about Delhi or not.

post = input("Enter your post : ")

# Convert both strings to lowercase and check whether Delhi exists in the post.
if ("delhi".lower() in post.lower()):
    print("This post is talking about Delhi.")

else:
    print("This post is not talking about Delhi.")