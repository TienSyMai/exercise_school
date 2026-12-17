temperatures = [20.0, 21.5, 19.0, 22.0, 20.5, 18.5]
temperatures_even = temperatures[::2]
temperatures_odd = temperatures[1::2]

print(f"Temperatures with even indices: {temperatures_even}")
print(f"Temperatures with odd indices: {temperatures_odd}")

temperatures_even_kelvin = [t + 273.15 for t in temperatures_even]
temperatures_odd_kelvin = [t + 273.15 for t in temperatures_odd]

print(f"Temperature even indices in kelvin {temperatures_even_kelvin}")
print(f"Temperature odd indices in kelvin {temperatures_odd_kelvin}")

t_large = [t for t in temperatures if t >= 20]
print(f"temperatures greater than 20 degree: {t_large}")

print(f"""Number of elements in temperatures list: {len(temperatures)}
Number of elements in even temp: {len(temperatures_even)}
Number of elements in odd temp: {len(temperatures_odd)}""")