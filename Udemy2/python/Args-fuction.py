
def addnum(*nums):
    total=0
    for n in nums:
        total=total+n
    return total
print(addnum(1,2,3))
print(addnum(1,2,3,4))
print(addnum(1,2,3,4,5))