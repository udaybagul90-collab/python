class a:
     
     id = 10

     def test(self):
          print("class A")

class b(a):
     
     id = 50

     def semple(self):
            print(self.id) 
            print(a.id) 
     
b  = b()
b.semple()
b.test()
