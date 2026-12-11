
def min_max(a_arg, b_arg, c_arg):
    numbers = [a_arg, b_arg, c_arg]
    
    lowest = numbers[0]
    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num
        if num < lowest:
            lowest = num
    return lowest, largest

a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))

low, high = min_max(a, b, c)

print (f"low = {low}, high = {high}") 