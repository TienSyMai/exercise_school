import math 
data = [[0.0, 1.5], [1.0, 2.0], [2.0, 2.8], [3.0, 3.6]]

time = data[2][0]
position = data[2][1]
print(f"Third measurement -> Time: {time}, Position: {position}")

time_list = [couple_number[0] for couple_number in data]
position_list = [couple_number[1] for couple_number in data]

position_avg = sum(position_list)/len(position_list)

print("Average position:", position_avg)