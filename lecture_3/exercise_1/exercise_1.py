# hypothenuse: canh huyen
# right triangle: tam giac vuong
def hypo(a_arg, b_arg):
    hypothenuse = (a_arg**2 + b_arg**2)**0.5
    return hypothenuse

a = float(input("Enter a: "))
b = float(input("Enter b: "))
hypothenuse = hypo(a, b)
print(f"the value of hypothenuse: {round(hypothenuse, 2)}")
