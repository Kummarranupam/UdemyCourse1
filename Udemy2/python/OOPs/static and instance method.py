class Student:

    @staticmethod
    def exampattern(self):
        print("This is the statics method exam pattern of the student")


    def attendance(self):
        print("This is the instance method attendance of the student")


std = Student()
std.exampattern(10)
std.attendance()


