import re

username = input("Enter username :")

name = re.match("^[a-z]+$", username)

if name is None:
    print("Invalid username")
else:
    print(username)