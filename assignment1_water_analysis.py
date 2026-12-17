"""
BT-101 Engineering Chemistry - Assignment 1
Water Analysis and Hardness Calculation

Formula given in the assignment:
Hardness (mg/L as CaCO3) = (V x M x 100000) / S
V = EDTA volume (mL), M = EDTA molarity, S = water sample volume (mL)
"""

def positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a value greater than zero.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a numeric value.")

def non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter zero or a positive value.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a numeric value.")

def hardness_category(hardness):
    if hardness <= 60:
        return "Soft water"
    elif hardness <= 120:
        return "Moderately hard water"
    elif hardness <= 180:
        return "Hard water"
    return "Very hard water"

def calculate_total_hardness():
    print("\n--- Total Hardness by EDTA Titration ---")
    sample_volume = positive_float("Enter water sample volume (mL): ")
    edta_volume = non_negative_float("Enter EDTA consumed (mL): ")
    edta_molarity = positive_float("Enter EDTA molarity (mol/L): ")

    hardness = (edta_volume * edta_molarity * 100000) / sample_volume
    print(f"\nTotal hardness = {hardness:.2f} mg/L (ppm) as CaCO3")
    print(f"Water category = {hardness_category(hardness)}")

def calculate_hardness_percentages():
    print("\n--- Temporary and Permanent Hardness Contribution ---")
    temporary = non_negative_float("Enter temporary hardness (mg/L as CaCO3): ")
    permanent = non_negative_float("Enter permanent hardness (mg/L as CaCO3): ")
    total = temporary + permanent

    if total == 0:
        print("Both values are zero; percentage contribution cannot be calculated.")
        return

    temporary_percent = temporary / total * 100
    permanent_percent = permanent / total * 100
    print(f"Total hardness = {total:.2f} mg/L as CaCO3")
    print(f"Temporary hardness = {temporary_percent:.2f}%")
    print(f"Permanent hardness = {permanent_percent:.2f}%")

def main():
    while True:
        print("\n========== WATER QUALITY ANALYSIS ==========")
        print("1. Calculate total hardness using EDTA")
        print("2. Calculate temporary and permanent hardness percentages")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            calculate_total_hardness()
        elif choice == "2":
            calculate_hardness_percentages()
        elif choice == "3":
            print("Thank you. Program closed.")
            break
        else:
            print("Invalid choice. Please select 1, 2 or 3.")

if __name__ == "__main__":
    main()
