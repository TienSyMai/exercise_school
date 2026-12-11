import math

x = list(range(1,101))

even_count = 0
odd_count = 0

for num in x:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

y = [num for num in x if num not in [3, 6, 15]]

print(f"number of even: {even_count}")
print(f"number of odd: {odd_count}")
print(y)