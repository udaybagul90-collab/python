import re

st = "sun in ritses in eaikst in "

k = re.match("sun", st)
k1 = re.search("in", st)
k2 = re.findall("in", st)
k3 = re.finditer("in", st)
k4 = re.sub("in", "on", st)
k5 = re.split(" ", st)


print(k)
print(k1)
print(k2)

print(next(k3))
print(next(k3))
print(next(k3))

print(k4)
print(k5)


