values = [4, 7, 4, 9, 2, 7, 4]

max_value = max(values)
min_value = min(values)
print(f"Numbers of measurements are: {len(values)}")
print(f"Max value is: {max_value}")
print(f"Min value is: {min_value}\n")


print(f"Number 4 appears {values.count(4)} times")
print(f"First index of 4 is: {values.index(4)}\n")
if 9 in values:
    print("9 is in the list")
else:
    print("9 is not in the list")

if 10 in values:
    print("10 is in the list\n")
else:
    print("10 is not in the list\n")

doubled_value = [value * 2 for value in values]
print(f"{doubled_value}")
