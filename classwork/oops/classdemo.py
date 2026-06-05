class pen:
    price=10
    color="red"
    company="cello"

    def towrite(self):
        print(self.price,self.color,self.company)

p1 = pen()
p1.price=50
p1.towrite()

p2 = pen()
p2.price=500
p2.towrite()