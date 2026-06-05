# name 
# price
# qty

class product:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty
    
    def display(self):
        print("product name:", self.name)
        print("product price:", self.price)
        print("product quantity:", self.qty)

p1 = product("laptop", 50000, 10)
p1.display()

p2 = product("mobile", 20000, 20)
p2.display()