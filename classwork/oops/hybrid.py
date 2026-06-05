class a:
    
    def display(self):
        print("This is class A")

class b(a):

    def print(self):
        print("This is class B")

class c(b):

    def show(self):
        print("This is class C")

class d(c,b):

    def info(self):
        print("This is class D")

d = d()

d.display()
d.print()
d.show()
d.info()


c = c()
c.display()
c.show()

b = b()
b.display()
b.print()

