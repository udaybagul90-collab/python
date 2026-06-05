import re
email = input("Enter email :")

k = re.match("^[a-z0-9-]+@[a-z]+\\.[a-z]+$", email)

if k is None:
    print("Invalid email")
else:
    print(email)