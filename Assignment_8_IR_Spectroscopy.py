# BT-101 Engineering Chemistry - Assignment 8
# IR Functional Group Identification (Menu-Driven Program)

ir_database = [
    {"range": (3200, 3600), "group": "O–H (Alcohol / Phenol, broad hydrogen-bonded)"},
    {"range": (3300, 3500), "group": "N–H (Amine / Amide)"},
    {"range": (2850, 3000), "group": "C–H (Alkane sp3 stretching)"},
    {"range": (2500, 3300), "group": "O–H (Carboxylic acid, very broad)"},
    {"range": (2100, 2260), "group": "C≡C (Alkyne) or C≡N (Nitrile)"},
    {"range": (1680, 1750), "group": "C=O (Carbonyl: Aldehyde, Ketone, Carboxylic Acid, Ester)"},
    {"range": (1600, 1680), "group": "C=C (Alkene stretching)"},
    {"range": (1000, 1300), "group": "C–O (Alcohol, Ether, Ester, Carboxylic Acid)"}
]

def identify_ir_peak():
    peak = float(input("\nEnter IR Absorption Wavenumber (cm^-1): "))
    matches = []
    for entry in ir_database:
        low, high = entry["range"]
        if low <= peak <= high:
            matches.append(f"{entry['group']} [{low}–{high} cm^-1]")

    print(f"\nInput Wavenumber: {peak} cm^-1")
    if matches:
        print("Probable Functional Group(s):")
        for m in matches:
            print(f"  -> {m}")
    else:
        print("No major standard functional group matched in database (may lie in fingerprint region <1500 cm^-1).")

def view_reference_table():
    print("\n--- IR Absorption Reference Table ---")
    print(f"{'Wavenumber Range (cm^-1)':<28} {'Functional Group'}")
    print("-" * 75)
    for entry in ir_database:
        low, high = entry["range"]
        print(f"{f'{low} - {high}':<28} {entry['group']}")

while True:
    print("\n=== Assignment 8: IR Functional Group Identification ===")
    print("1. Identify Functional Group from IR Peak (cm^-1)")
    print("2. View IR Absorption Reference Table")
    print("3. Exit")
    choice = input("Enter choice (1-3): ")
    if choice == '1':
        identify_ir_peak()
    elif choice == '2':
        view_reference_table()
    elif choice == '3':
        break
    else:
        print("Invalid choice.")
