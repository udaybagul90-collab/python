# def after(func):
#     def execute():
#         func()
#         print("after")
#     return execute   

# def before(func):   
#     def execute():
#         print("before")
#         func()
#     return execute

# @afters
# @before
# def display():
#     print("display function")

# display()

# -----------------------------decorator with argument----------------------------

# def int(func):
#     def execute(a):
#         func()
#         if type(a) == int:
#             return a
#         else:
#             print("not an integer")

#     return execute

# def str(func):
#     def execute(a):
#          func()
#         if type(a) == str:
#             return a
#         else:
#             print("not a string")
   
#     return execute
           
        

def numonly(func):
    def execute(a):
        if str(a).isdigit():
            return func(a)
        else:
            print("not a number")
    return execute

def stronly(func):
    def execute(a):
        if str(a).isalpha():
            return func(a)
        else:
            print("not a string")
    return execute

@stronly
def get(a):
    print(a)

get("5")
    