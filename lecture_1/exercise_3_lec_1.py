import math

diameter = 4.56
radius = 4.56/2
pi = math.pi

perimeter = round(pi*diameter,3)
surface = round(pi*radius**2,3)

print(f"Perimeter: {perimeter} cm")
print(f"Surface:{surface} cm^2")