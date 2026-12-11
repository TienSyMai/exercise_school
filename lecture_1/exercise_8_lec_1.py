import math

choice = int(input("enter '1' if you want to conver degree to rad, enter '2' if you want to convert rad to degree: "))

if choice == 1:
    degree = float(input("Enter degree: "))
    
    rad_calculate = degree*math.pi/180
    print(rad_calculate)

elif choice == 2:
    rad_string = input("Enter rad (you pi): ")
    rad = eval(rad_string, {"pi": math.pi})
    degree_calculate = rad*180/math.pi
    print(degree_calculate)
else:
    print("Your may be enter wrong number")