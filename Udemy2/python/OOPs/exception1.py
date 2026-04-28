#Example 1
print("Starting of the code")

try:
    print(5/0)
# If exceptions occurs in the try block then only except block will execute
except:
    print("We are in the catch block")

print("End of the code")

#example 2
print("Starting of the code")

try:
    print(5/1)
# If exceptions occurs in the try block then only except block will execute
except:
    print("We are in the catch block")

print("End of the code")

#Example 3
print("Starting of the code")
try:
    print(5/0)
# If exceptions occurs in the try block then only except block will execute
except ZeroDivisionError:
    print("We are in the Zero catch block")
except IndexError:
    print("We are in the Index catch block")
except :
    print("We are in the catch block")
print("End of the code")