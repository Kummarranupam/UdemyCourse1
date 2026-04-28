# Simple pyramid
n = 5
for i in range(1, n + 1):
    print("*" * i)



n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)


n = 5
for i in range(n, 0, -1):
    print("*" * i)


n = 5
# Upper half
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
# Lower half
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))


n = 5
# Upper half of diamond
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))



n = 5
# Lower half of diamond
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))