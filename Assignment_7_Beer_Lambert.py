# BT-101 Engineering Chemistry - Assignment 7
# Beer-Lambert Law Calculator (UV Spectroscopy): A = epsilon * c * l

def beer_lambert_calculator():
    print("\n=== Assignment 7: Beer-Lambert Law Calculator ===")
    A = float(input("Enter Absorbance (A) [unitless]: "))
    epsilon = float(input("Enter Molar Absorptivity (ε) [L mol^-1 cm^-1]: "))
    l = float(input("Enter Path Length (l) [cm]: "))

    if epsilon <= 0 or l <= 0:
        print("Error: Molar absorptivity and path length must be greater than 0.")
        return

    c = A / (epsilon * l)
    print(f"\nFormula: c = A / (ε * l)")
    print(f"Calculated Concentration (c) = {c:.6f} mol/L (M)")

while True:
    beer_lambert_calculator()
    again = input("\nCalculate another sample? (y/n): ").strip().lower()
    if again != 'y':
        break
