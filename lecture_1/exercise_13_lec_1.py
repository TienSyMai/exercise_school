time_list_input = input("Enter severals time in seconds" 
                            "(seperated by a space for each time: ").split()
g = 9.81
time_list = [float(num) for num in time_list_input]
distances_list = [0.5 * g * t ** 2 for t in time_list]

print (distances_list)