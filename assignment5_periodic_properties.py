"""
BT-101 Engineering Chemistry - Assignment 5
Electronic Configuration and Periodic Properties

Supports atomic numbers 1-118. The first-20-elements database is
available as a separate menu option. Chromium and copper exceptions
are handled explicitly.
"""

ELEMENTS = [
    (1,"H","Hydrogen"), (2,"He","Helium"), (3,"Li","Lithium"), (4,"Be","Beryllium"),
    (5,"B","Boron"), (6,"C","Carbon"), (7,"N","Nitrogen"), (8,"O","Oxygen"),
    (9,"F","Fluorine"), (10,"Ne","Neon"), (11,"Na","Sodium"), (12,"Mg","Magnesium"),
    (13,"Al","Aluminium"), (14,"Si","Silicon"), (15,"P","Phosphorus"), (16,"S","Sulfur"),
    (17,"Cl","Chlorine"), (18,"Ar","Argon"), (19,"K","Potassium"), (20,"Ca","Calcium"),
    (21,"Sc","Scandium"), (22,"Ti","Titanium"), (23,"V","Vanadium"), (24,"Cr","Chromium"),
    (25,"Mn","Manganese"), (26,"Fe","Iron"), (27,"Co","Cobalt"), (28,"Ni","Nickel"),
    (29,"Cu","Copper"), (30,"Zn","Zinc"), (31,"Ga","Gallium"), (32,"Ge","Germanium"),
    (33,"As","Arsenic"), (34,"Se","Selenium"), (35,"Br","Bromine"), (36,"Kr","Krypton"),
    (37,"Rb","Rubidium"), (38,"Sr","Strontium"), (39,"Y","Yttrium"), (40,"Zr","Zirconium"),
    (41,"Nb","Niobium"), (42,"Mo","Molybdenum"), (43,"Tc","Technetium"), (44,"Ru","Ruthenium"),
    (45,"Rh","Rhodium"), (46,"Pd","Palladium"), (47,"Ag","Silver"), (48,"Cd","Cadmium"),
    (49,"In","Indium"), (50,"Sn","Tin"), (51,"Sb","Antimony"), (52,"Te","Tellurium"),
    (53,"I","Iodine"), (54,"Xe","Xenon"), (55,"Cs","Cesium"), (56,"Ba","Barium"),
    (57,"La","Lanthanum"), (58,"Ce","Cerium"), (59,"Pr","Praseodymium"), (60,"Nd","Neodymium"),
    (61,"Pm","Promethium"), (62,"Sm","Samarium"), (63,"Eu","Europium"), (64,"Gd","Gadolinium"),
    (65,"Tb","Terbium"), (66,"Dy","Dysprosium"), (67,"Ho","Holmium"), (68,"Er","Erbium"),
    (69,"Tm","Thulium"), (70,"Yb","Ytterbium"), (71,"Lu","Lutetium"), (72,"Hf","Hafnium"),
    (73,"Ta","Tantalum"), (74,"W","Tungsten"), (75,"Re","Rhenium"), (76,"Os","Osmium"),
    (77,"Ir","Iridium"), (78,"Pt","Platinum"), (79,"Au","Gold"), (80,"Hg","Mercury"),
    (81,"Tl","Thallium"), (82,"Pb","Lead"), (83,"Bi","Bismuth"), (84,"Po","Polonium"),
    (85,"At","Astatine"), (86,"Rn","Radon"), (87,"Fr","Francium"), (88,"Ra","Radium"),
    (89,"Ac","Actinium"), (90,"Th","Thorium"), (91,"Pa","Protactinium"), (92,"U","Uranium"),
    (93,"Np","Neptunium"), (94,"Pu","Plutonium"), (95,"Am","Americium"), (96,"Cm","Curium"),
    (97,"Bk","Berkelium"), (98,"Cf","Californium"), (99,"Es","Einsteinium"), (100,"Fm","Fermium"),
    (101,"Md","Mendelevium"), (102,"No","Nobelium"), (103,"Lr","Lawrencium"), (104,"Rf","Rutherfordium"),
    (105,"Db","Dubnium"), (106,"Sg","Seaborgium"), (107,"Bh","Bohrium"), (108,"Hs","Hassium"),
    (109,"Mt","Meitnerium"), (110,"Ds","Darmstadtium"), (111,"Rg","Roentgenium"), (112,"Cn","Copernicium"),
    (113,"Nh","Nihonium"), (114,"Fl","Flerovium"), (115,"Mc","Moscovium"), (116,"Lv","Livermorium"),
    (117,"Ts","Tennessine"), (118,"Og","Oganesson")
]

# Aufbau filling order: orbital, maximum electron capacity
ORBITALS = [
    ("1s",2), ("2s",2), ("2p",6), ("3s",2), ("3p",6),
    ("4s",2), ("3d",10), ("4p",6), ("5s",2), ("4d",10),
    ("5p",6), ("6s",2), ("4f",14), ("5d",10), ("6p",6),
    ("7s",2), ("5f",14), ("6d",10), ("7p",6)
]

EXCEPTIONS = {
    24: [("1s",2),("2s",2),("2p",6),("3s",2),("3p",6),("4s",1),("3d",5)],
    29: [("1s",2),("2s",2),("2p",6),("3s",2),("3p",6),("4s",1),("3d",10)]
}

def get_configuration(z):
    if z in EXCEPTIONS:
        return EXCEPTIONS[z]
    remaining = z
    config = []
    for orbital, capacity in ORBITALS:
        if remaining <= 0:
            break
        electrons = min(remaining, capacity)
        config.append((orbital, electrons))
        remaining -= electrons
    return config

def configuration_text(config):
    return " ".join(f"{orbital}{count}" for orbital, count in config)

def shell_distribution(config):
    shells = {}
    for orbital, count in config:
        shell_number = int(orbital[0])
        shells[shell_number] = shells.get(shell_number, 0) + count
    return shells

def periodic_details(z):
    config = get_configuration(z)
    shells = shell_distribution(config)
    period = max(shells)
    last_orbital = config[-1][0]
    block = last_orbital[-1]
    if block == "f":
        classification = "Inner-transition element"
    elif block == "d":
        classification = "Transition element"
    else:
        classification = "Representative element"

    # For this assignment, valence electrons means electrons in the outermost shell.
    valence = shells.get(period, 0)
    return config, period, block, classification, valence, shells

def display_element(z):
    if not 1 <= z <= 118:
        print("Atomic number must be between 1 and 118.")
        return
    atomic_number, symbol, name = ELEMENTS[z - 1]
    config, period, block, classification, valence, shells = periodic_details(z)
    print(f"\nElement: {name} ({symbol})")
    print(f"Atomic number: {atomic_number}")
    print(f"Electronic configuration: {configuration_text(config)}")
    print("Shell-wise distribution:", ", ".join(f"{k}:{v}" for k, v in shells.items()))
    print(f"Period: {period}")
    print(f"Block: {block}-block")
    print(f"Valence electrons (outermost shell): {valence}")
    print(f"Classification: {classification}")

def first_twenty_database():
    print("\nFIRST 20 ELEMENTS DATABASE")
    print(f"{'Z':<4}{'Symbol':<8}{'Element':<15}{'Electronic configuration':<42}{'Valence e-'}")
    print("-" * 85)
    for z, symbol, name in ELEMENTS[:20]:
        config, period, block, classification, valence, shells = periodic_details(z)
        print(f"{z:<4}{symbol:<8}{name:<15}{configuration_text(config):<42}{valence}")

def main():
    while True:
        print("\n========== PERIODIC PROPERTIES CALCULATOR ==========")
        print("1. Find details using atomic number")
        print("2. Display database of first 20 elements")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            try:
                z = int(input("Enter atomic number (1-118): "))
                display_element(z)
            except ValueError:
                print("Please enter a whole number.")
        elif choice == "2":
            first_twenty_database()
        elif choice == "3":
            print("Program closed.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
