class pen:
    def __init__(self,price,color,company):
        self.price=price
        self.color=color
        self.company=company

    def dicplay(self):
        print(self.price,self.color,self.company)

class notebook(pen):
    def __init__(self,price,color,company,pages):
        super().__init__(price,color,company)
        self.pages=pages

    def dicplay(self):
            print(self.price,self.color,self.company,self.pages)

p1 = pen(10,"red","cello")
p1.dicplay()
       
n1 = notebook(50,"blue","cello",100)
n1.dicplay()
        