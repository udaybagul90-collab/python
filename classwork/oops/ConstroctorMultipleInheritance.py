class a:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        print("A constructor is called")

    def display(self):
        print("A display method is called")
        # print(self.x,self.y)

class b:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        print("B constructor is called")

    def display(self):
        print("B display method is called")
        # print(self.x,self.y)

class c(b,a):
    def __init__(self,x,y):
        b(x,y).__init__(x,y)
        

c = c(10,20)
c.display()
           