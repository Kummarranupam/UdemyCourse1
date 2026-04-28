names = ["Ram", "Sita","Suresh","Chitu","Mahesh","Ram"]
if "Ram" in names:
    print("Ram is present in the list")
else:
    print("Ram is not present in the list")

print(names.count("Ram"))

a=20
b=15

if a>b:
    print("a is greater than b")  # if first statement is true then moves to second
    c=4
    if a>c:
        print("a is greater than c also")