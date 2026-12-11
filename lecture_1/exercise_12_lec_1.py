h = float(input("Enter height of the tower (in meter): "))
t = float(input("Enter time of traveling: "))
g = 9.81
s = 0.5 * g * t**2
height_above_ground = h - s

if height_above_ground <= 0:
    print("The height above ground is 0")
else:
    print("The height above ground is: ", height_above_ground, "m")