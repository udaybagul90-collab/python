# f = open("test.txt", "w")
# f.write("Hello, World!\n")
# f.write("Welcome to file handling in Python.\n")
# f.close()

# f = open("test.txt","a")
# f.writelines(["This is the first line.\n", "This is the second line.\n"])
# f.close()


# f = open("test.txt", "r")
# data = f.read()
# print(data)
# f.close()

# f = open("test1.txt", "w")
# f.write("hello\n java\n  hello\n pyython\n")
# f.close()
# ---------------------------------------------
# f = open("test1.txt", "r")
# while True:
#     data = f.readline()
#     if data.startswith("p"):
#         print(data)

        
#     if not data:
#         break  

# with open("test.txt", "r") as f:
#     print(f.tell())
#     f.seek(18)
#     data=f.read()
#     print(data)
#     print(f.tell())



# import json
# d = {"name": "Alice", "age": 30, "city": "New York"}
# with open("data.json", "w") as f:
#     json.dump(d, f)


# import json
# with open("data.json", "r") as f:
#     data = json.load(f)
#     print(data)


# with open("IMG_2766.png", "rb") as f:
#     data = f.read()
#     print(data)
    