import math

x1, y1 = input("Enter x1, y1 (seperated by a space e.g.: 12.2 23.2): ").split()
x1 = float(x1)
y1 = float(y1)

x2, y2 = input("Enter x2, y2 (seperated by a space e.g.: 12.2 23.2): ").split()

x2 = float(x2)
y2 = float(y2)

square_distance = (x2-x1)**2 + (y2-y1)**2
distance = math.sqrt(square_distance)

print("Result: ", distance)