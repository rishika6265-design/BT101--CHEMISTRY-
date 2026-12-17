"""
BT-101 Engineering Chemistry - Assignment 3
Lubricant Property Calculator

The VI calculation below uses the commonly used D2270 polynomial
approximations for L and H over the limited range 2 <= viscosity at
100 C <= 70 cSt. It is an estimate, not a replacement for the complete
ASTM D2270 tables/calculation outside that range.
"""

def number(prompt, minimum=None):
    while True:
        try:
            value = float(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Enter a value greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")

def estimate_vi(v40, v100):
    # D2270 polynomial approximations for reference oils, limited range.
    y = v100
    L = 0.8353 * y**2 + 14.67 * y - 216
    H = 0.1684 * y**2 + 11.85 * y - 97

    if not (2 <= y <= 70):
        return None, "The built-in approximation is intended for v100 from 2 to 70 cSt."
    if v40 <= 0 or v100 <= 0:
        return None, "Viscosities must be greater than zero."
    if L <= H or L <= v40:
        return None, "The entered values are outside the reliable range of this estimate."

    if v40 <= H:
        # ASTM D2270 high-VI relationship:
        # N = (log10(H) - log10(U)) / log10(Y)
        # VI = ((10**N - 1) / 0.00715) + 100
        N = (math.log10(H) - math.log10(v40)) / math.log10(y)
        vi = ((10**N - 1) / 0.00715) + 100
        return vi, "Estimated using the high-VI relationship."
    vi = ((L - v40) / (L - H)) * 100
    return vi, "Estimated using the VI <= 100 relationship."

import math

def read_lubricant(label):
    print(f"\nEnter details for {label}:")
    v40 = number("Kinematic viscosity at 40 C (cSt): ", 0.000001)
    v100 = number("Kinematic viscosity at 100 C (cSt): ", 0.000001)
    ratio = v40 / v100

    flash = number("Flash point (C): ")
    fire = number("Fire point (C): ")
    cloud = number("Cloud point (C): ")
    pour = number("Pour point (C): ")

    vi, note = estimate_vi(v40, v100)
    print(f"\n{label} RESULTS")
    print(f"Viscosity ratio (v40/v100) = {ratio:.3f}")
    if vi is None:
        print("Viscosity Index = Could not be estimated.")
        print("Reason:", note)
    else:
        print(f"Estimated Viscosity Index (VI) = {vi:.2f}")
        print(note)

    if fire > flash:
        print("Flash/fire point check: Valid (fire point is higher than flash point).")
    else:
        print("Flash/fire point check: Review values (fire point should be higher than flash point).")
    print(f"Cloud point = {cloud:.2f} C")
    print(f"Pour point = {pour:.2f} C")

    return {"name": label, "v40": v40, "v100": v100, "ratio": ratio, "vi": vi}

def main():
    print("========== LUBRICANT PROPERTY CALCULATOR ==========")
    first = read_lubricant("Lubricant 1")
    second = read_lubricant("Lubricant 2")

    print("\n--- COMPARISON ---")
    if first["vi"] is None or second["vi"] is None:
        print("A reliable comparison cannot be made because one or both VI values")
        print("were outside the supported approximation range.")
    elif first["vi"] > second["vi"]:
        print("Lubricant 1 has the higher estimated viscosity index.")
    elif second["vi"] > first["vi"]:
        print("Lubricant 2 has the higher estimated viscosity index.")
    else:
        print("Both lubricants have the same estimated viscosity index.")

if __name__ == "__main__":
    main()
