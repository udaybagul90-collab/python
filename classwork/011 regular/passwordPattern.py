import re

password = input("Enter password :")

k = re.match("^[A-Za-z0-9 #?! @$ %^&*-]{8,15}$",password)

if k is None:
    print("Invalid password")
else:
    print(password)

