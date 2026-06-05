class cal:

    def _int_(self,a,b):
        self.a = a
        self.b = b

    def _add_(self, other):
        return self.a + other.a, self.b + other.b
    
    def _mul_(self, other):
        return self.a*other.a, self.b*other.b
    
c = cal(8,9)
c1 = cal(1,5)

k=c+c1
print(k)
