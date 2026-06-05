# update the dictionary

a = {
    "name": "Vinay",
    "age": 20
}

a["age"] = 21

print(a)


# merge two list in a dictionary

keys = ["name", "age", "city"]
values = ["Uday", 20, "Surat"]

d = {}

for i in range(len(keys)):
    d[keys[i]] = values[i]

print(d)
