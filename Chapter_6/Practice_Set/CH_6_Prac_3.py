"""A spam comment is defined as a text containing following keywords: “Make a lot ofmoney”, “buy now”, “subscribe this”, “click this”. 
Write a program to detect these spams."""

message = str(input("Enter Message : "))

k1 = "make a lot of money"
k2 = "buy now"
k3 = "subscribe this"
k4 = "click this"

if((k1 in message) or (k2 in message) or (k3 in message) or (k4 in message)):
    print("This is a Spam Message.")

else:
    print("Not Spam.")