class student:
    __id=10
    __name="uday"

    def set_id(self,id):
        self.__id=id
    
    def get_id(self):
        return self.__id
    
    def set_name(self,name):
        self.__name=name

    def get_name(self):
        return self.__name
    
s = student()
print(s.get_id())
s.set_id(20)
s.set_name("uday kumar")
print(s.get_id())
print(s.get_name())