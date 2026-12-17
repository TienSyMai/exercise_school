import math
radii = [2, 3, 5, 8, 10] 

surface_area = [4 * math.pi * r**2 for r in radii]
volumn = [ (4 * math.pi * r**3)/3 for r in radii]
print(f"Surface list in nm^2: {surface_area}")
print(f"Volumn list in nm^3: {volumn} ")

surface_to_volumn = [3/r for r in radii] # surface_to_volumn = [s/v for s, v in zip(surface_area, volumn)]
print(f"surface to ratio list: {surface_to_volumn}")

max_ratio = max(surface_to_volumn)
max_index = surface_to_volumn.index(max_ratio)
best_radii = radii[max_index]


print(f"radius corresponding to the largest surface-to-volume ratio: {best_radii} nm")