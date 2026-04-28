class ParentClass:
    def ParentAssert(self):
        print("Parent Assert")


class ChildClass(ParentClass):
    def ChildAssert(self):
        print("Child Assert")

obj = ChildClass()
obj.ParentAssert()
obj.ChildAssert()
