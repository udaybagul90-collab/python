import re 
num = input("Enter Phone number :")

k = re.findall(r"^[0-9]{10}$", num)

if k is None:
    print("Invalid Phone number")
else: 
    print(num, "is a valid phone number")