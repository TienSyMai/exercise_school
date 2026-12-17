readings = [2.1, 2.4, 9.9, 2.6, 2.4]

readings.remove(9.9)
print(f"after remove: {readings}")
readings.append(2.8)
print(f"after append: {readings}")
pop_value = readings.pop()
print(f"pop value: {pop_value} and after pop : {readings}\n")

readings.sort()
print(f"increasing list: {readings}")
readings.reverse()
print(f"decreasing list: {readings}")