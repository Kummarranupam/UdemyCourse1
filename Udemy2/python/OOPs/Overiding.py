class ParentClass:

    def ParentAsset(self):
        print("This is Parent class")

    def Buyland(self):
        print("Buy land in parent class")

class ChildClass(ParentClass):

    def ChildAsset(self):
        print("This is child class")

    def Buyland(self):
        print("Buy land in child class")

obj = ChildClass()
obj.Buyland()
