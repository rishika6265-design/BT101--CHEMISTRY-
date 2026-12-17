"""
BT-101 Engineering Chemistry - Assignment 2
Boiler Water Treatment and Softening

For the calculation, enter each salt contribution as mg/L expressed
as CaCO3 equivalents. The program uses the theoretical stoichiometric
lime-soda relationships:

Lime as Ca(OH)2 (mg/L) = 0.74 x [Ca temporary + 2(Mg temporary) + Mg permanent]
Soda ash as Na2CO3 (mg/L) = 1.06 x [Ca permanent + Mg permanent]

The temporary/permanent split is requested because the assignment does
not specify the chemical form of the calcium and magnesium salts.
"""

def non_negative(prompt):
    while True:
        try:
            x = float(input(prompt))
            if x < 0:
                print("Enter zero or a positive number.")
                continue
            return x
        except ValueError:
            print("Please enter a valid number.")

def positive(prompt):
    while True:
        try:
            x = float(input(prompt))
            if x <= 0:
                print("Enter a value greater than zero.")
                continue
            return x
        except ValueError:
            print("Please enter a valid number.")

def lime_soda_calculation():
    print("\n--- Lime-Soda Requirement Calculator ---")
    volume_l = positive("Volume of water to be treated (litres): ")
    print("\nEnter hardness contributions in mg/L as CaCO3.")
    ca_temp = non_negative("Calcium temporary hardness: ")
    mg_temp = non_negative("Magnesium temporary hardness: ")
    ca_perm = non_negative("Calcium permanent hardness: ")
    mg_perm = non_negative("Magnesium permanent hardness: ")

    lime_mg_l = 0.74 * (ca_temp + 2 * mg_temp + mg_perm)
    soda_mg_l = 1.06 * (ca_perm + mg_perm)

    lime_total_g = lime_mg_l * volume_l / 1000
    soda_total_g = soda_mg_l * volume_l / 1000

    print("\nTHEORETICAL CHEMICAL REQUIREMENT")
    print(f"Lime requirement as Ca(OH)2 = {lime_mg_l:.2f} mg/L")
    print(f"Soda requirement as Na2CO3 = {soda_mg_l:.2f} mg/L")
    print(f"Total lime required for {volume_l:.2f} L = {lime_total_g:.2f} g")
    print(f"Total soda required for {volume_l:.2f} L = {soda_total_g:.2f} g")
    print(f"Total chemicals = {lime_total_g + soda_total_g:.2f} g")
    print("\nNote: These are theoretical quantities; practical treatment may require")
    print("allowances for purity, excess reagent and actual water analysis.")

METHODS = {
    "1": {
        "name": "Lime-Soda Process",
        "principle": "Calculated quantities of lime [Ca(OH)2] and soda ash [Na2CO3] "
                     "convert dissolved calcium and magnesium salts into insoluble "
                     "precipitates, which are removed by settling and filtration.",
        "advantages": [
            "Suitable for treating large quantities of water.",
            "Economical for water having high hardness.",
            "Can also reduce acidity and remove some dissolved impurities."
        ]
    },
    "2": {
        "name": "Zeolite Process",
        "principle": "Sodium zeolite exchanges its sodium ions with calcium and "
                     "magnesium ions present in hard water, producing soft water.",
        "advantages": [
            "Simple and compact equipment.",
            "Continuous operation is possible.",
            "Zeolite can be regenerated using concentrated sodium chloride solution."
        ]
    },
    "3": {
        "name": "Ion Exchange Process",
        "principle": "Cation-exchange resin replaces positive ions with H+ ions, "
                     "and an anion-exchange resin replaces negative ions with OH- ions. "
                     "H+ and OH- combine to form water.",
        "advantages": [
            "Produces very low-hardness, demineralized water.",
            "Removes both cations and anions.",
            "Useful where high-purity water is required, such as in boilers."
        ]
    }
}

def compare_methods():
    while True:
        print("\n--- WATER-SOFTENING METHODS ---")
        print("1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Display all methods")
        print("5. Return to main menu")
        choice = input("Choose an option (1-5): ").strip()

        if choice in METHODS:
            method = METHODS[choice]
            print(f"\n{method['name']}")
            print("Working principle:", method["principle"])
            print("Major advantages:")
            for advantage in method["advantages"]:
                print(" -", advantage)
        elif choice == "4":
            for method in METHODS.values():
                print(f"\n{method['name']}")
                print("Working principle:", method["principle"])
                print("Major advantages:")
                for advantage in method["advantages"]:
                    print(" -", advantage)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def main():
    while True:
        print("\n========== WATER SOFTENING SYSTEM ==========")
        print("1. Calculate lime and soda requirement")
        print("2. Learn and compare softening methods")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            lime_soda_calculation()
        elif choice == "2":
            compare_methods()
        elif choice == "3":
            print("Program closed.")
            break
        else:
            print("Invalid choice. Please select 1, 2 or 3.")

if __name__ == "__main__":
    main()
