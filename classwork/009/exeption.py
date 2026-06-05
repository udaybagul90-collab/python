# print("programs started")
# try:
#     a = 10
#     b = a / 0
#     print(b)
# except ZeroDivisionError as e:
#     print(e)
# else:
#     print("somthing")

# finally:
#     print("always executed")
# print("programs ended")

# # errors
# ZeroDivisionError
# # #  result = 10 / 0  # Division by zero

# ValueError
# # number = int("hello")  # Trying to convert a non-numeric string to an integer

# IndexError
# # my_list = [1, 2, 3]
# #  print(my_list[5])  # Accessing an index that doesn't exist

# KeyError
# # my_dict = {"name": "Anjali", "city": "Ahmedabad"}
# #  print(my_dict["subject"])  # Trying to access a non-existent key

# FileNotFoundError
# # open("non_existent_file.txt", "r") as file:  # Trying to open a file that doesn't exist

# TypeError
# #  result = "hello" + 10  # Trying to add a string and an integer

# # ----------------------------AttributeError-------------
# AttributeError
# # class MyClass:
# #     def greet(self):
# #         print("Hello!")

# # try:
# #     obj = MyClass()
# #     obj.say_hello()  # Method does not exist

# #       print(my_variable)  # Using a variable that is not defined

def test():
    
    try:
        a=int(input("enter a number"))
        return a
    except Exception as e:
        print(e)
    finally:
        print("always executed")

print(test())