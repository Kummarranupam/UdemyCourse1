
#import Module3
from Module3 import ParentClass
class ChildClass:
    def Child_greeting(self):
        print("greeting from child class")

    # obj = Module3.ParentClass()
    # obj.parent_greeting()

obj1 = ParentClass()
obj1.parent_greeting()