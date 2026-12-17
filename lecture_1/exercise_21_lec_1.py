wavelengths_in_nanometer = [400, 450, 500, 550, 600] #nanometer
h = 6.62607015e-34
c = 2.99792458e8
eV = 1.602176634e-19

energies = [ ((h * c) / (wavelengh * 1e-9)) /  eV for wavelengh in wavelengths_in_nanometer] #in eV
print(f"Energies list in eV: {energies}")

print(f"Maximum energy: {round(max(energies), 3)}")
print(f"Minimum energy: {round(min(energies), 3)}")

wavelenghth_new = [wavelength for wavelength in wavelengths_in_nanometer 
                if ((h * c) / (wavelength * 1e-9)) /  eV > 2.5]

print(f"Wavelenghths exceed 2.5eV are: {wavelenghth_new}")



