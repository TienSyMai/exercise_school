import math

v_0 = float(input("Enter initial veloscity in m/s: "))
theta_deg = float(input("Enter initial shooting angle in degree: "))
time_list_string = input("Enter your list of time in seconds"
                        " (seperated by a space e.g.: 1 2 3 4): ").split()
g = 9.81

theta_rad = math.radians(theta_deg)
time_list_float = [float(time) for time in time_list_string]

x_coordinates = [round(v_0 * math.cos(theta_rad) * time, 3) for time in time_list_float]
y_coordinates = [round(v_0 * math.sin(theta_rad) * time - (g*time**2)/2, 3) for time in time_list_float]

print(f"x coordinates list: {x_coordinates}")
print(f"y coordinates list: {y_coordinates}")

