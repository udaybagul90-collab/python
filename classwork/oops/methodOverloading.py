from multipledispatch import dispatch

class cal:
    @dispatch(int,int)
    def add(self,a,b):
        print("Addition of two numbers is ",a+b)

    @dispatch(int,int,int)
    def add(self,a,b,c):
        print("Addition of three numbers is ",a+b+c)

c = cal()
c.add(10,20)
c.add(10,20,30)