testcases = [
    "TC_101_login",
    "TC_102_Progress",
    "TC_103_logout"
]

numbers = []
for testcase in testcases:
    # Split by '_' and take the second part (the number)
    parts = testcase.split('_')
    if len(parts) > 1:
        numbers.append(parts[1])

# Join the numbers with commas and print
output = ','.join(numbers)
print(output)