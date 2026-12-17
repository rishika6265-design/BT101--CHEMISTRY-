"""
BT-101 Engineering Chemistry - Assignment 4
Polymer Classification and Identification System
"""

POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "type": "Thermoplastic",
        "monomers": "Vinyl chloride (chloroethene)",
        "properties": "Good chemical and weather resistance; electrical insulator; "
                      "can be rigid or flexible depending on additives.",
        "applications": "Pipes, cable insulation, flooring, window frames and sheets."
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate / Acrylic)",
        "type": "Thermoplastic",
        "monomers": "Methyl methacrylate",
        "properties": "Transparent, lightweight, rigid and good weather resistance.",
        "applications": "Aircraft windows, signboards, lenses, display panels and light covers."
    },
    "teflon": {
        "name": "Teflon (PTFE)",
        "type": "Thermoplastic (high-performance fluoropolymer)",
        "monomers": "Tetrafluoroethylene",
        "properties": "Excellent chemical resistance, low coefficient of friction, "
                      "non-stick character and high thermal stability.",
        "applications": "Non-stick coatings, chemical equipment linings, seals and gaskets."
    },
    "nylon-6": {
        "name": "Nylon-6",
        "type": "Thermoplastic (polyamide)",
        "monomers": "Caprolactam (ring-opening polymerization)",
        "properties": "High tensile strength, abrasion resistance and toughness.",
        "applications": "Textile fibres, tyre cords, gears, bearings and machine parts."
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "type": "Thermoplastic (polyamide)",
        "monomers": "Hexamethylenediamine and adipic acid",
        "properties": "Strong, tough, abrasion-resistant and has good heat resistance.",
        "applications": "Textile fibres, carpets, tyre cords, engineering components and gears."
    },
    "polyester": {
        "name": "Polyester (commonly PET)",
        "type": "Thermoplastic (for PET)",
        "monomers": "Ethylene glycol and terephthalic acid",
        "properties": "Good strength, dimensional stability, chemical resistance and low moisture absorption.",
        "applications": "Textile fibres, films, beverage bottles and packaging."
    },
    "phenol-formaldehyde": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "type": "Thermosetting",
        "monomers": "Phenol and formaldehyde",
        "properties": "Hard, rigid, heat-resistant, chemically resistant and a good electrical insulator.",
        "applications": "Electrical switches, plugs, handles, laminates and molded components."
    },
    "urea-formaldehyde": {
        "name": "Urea-Formaldehyde Resin",
        "type": "Thermosetting",
        "monomers": "Urea and formaldehyde",
        "properties": "Hard, rigid, good surface finish and good electrical insulating properties.",
        "applications": "Plywood adhesives, particle boards, molded articles and electrical fittings."
    },
    "buna-n": {
        "name": "Buna-N (Nitrile Rubber)",
        "type": "Elastomer; vulcanized material forms a cross-linked thermosetting network",
        "monomers": "1,3-butadiene and acrylonitrile",
        "properties": "Excellent resistance to oils, fuels and many chemicals; flexible and tough.",
        "applications": "Oil seals, hoses, gaskets, fuel-system parts and gloves."
    },
    "buna-s": {
        "name": "Buna-S (Styrene-Butadiene Rubber, SBR)",
        "type": "Elastomer; vulcanized material forms a cross-linked thermosetting network",
        "monomers": "1,3-butadiene and styrene",
        "properties": "Good abrasion resistance, toughness and ageing resistance after compounding.",
        "applications": "Automobile tyres, footwear soles, conveyor belts and hoses."
    }
}

BIODEGRADABLE = {
    "pla": {
        "name": "PLA (Polylactic Acid)",
        "source": "Made from lactic acid, commonly obtained by fermentation of renewable sugars.",
        "uses": "Compostable packaging, disposable service items and some biomedical uses."
    },
    "phbv": {
        "name": "PHBV (Poly-beta-hydroxybutyrate-co-beta-hydroxyvalerate)",
        "source": "A microbial polyester produced by certain bacteria.",
        "uses": "Biodegradable packaging, agricultural films and selected biomedical applications."
    },
    "starch": {
        "name": "Starch-based polymer",
        "source": "Based on starch, often blended with other biodegradable materials.",
        "uses": "Compostable bags, loose-fill packaging and disposable packaging materials."
    }
}

def show_polymer(polymer):
    print(f"\nName: {polymer['name']}")
    print(f"Classification: {polymer['type']}")
    print(f"Monomer(s): {polymer['monomers']}")
    print(f"Important properties: {polymer['properties']}")
    print(f"Engineering applications: {polymer['applications']}")

def identify_polymer():
    print("\nAvailable polymers:")
    for key, value in POLYMERS.items():
        print(f" - {value['name']} [{key}]")
    query = input("\nEnter polymer name or key: ").strip().lower()
    normalized = query.replace(" ", "-").replace("_", "-")
    if normalized in POLYMERS:
        show_polymer(POLYMERS[normalized])
        return
    # Also allow common names without punctuation.
    for key, value in POLYMERS.items():
        if query == value["name"].lower():
            show_polymer(value)
            return
    print("Polymer not found. Please use one of the listed names.")

def show_all_polymers():
    for polymer in POLYMERS.values():
        show_polymer(polymer)
        print("-" * 65)

def biodegradable_menu():
    print("\n--- BIODEGRADABLE POLYMERS ---")
    print("1. PLA")
    print("2. PHBV")
    print("3. Starch-based polymer")
    print("4. Display all")
    choice = input("Choose an option (1-4): ").strip()
    selected = list(BIODEGRADABLE.values()) if choice == "4" else (
        [list(BIODEGRADABLE.values())[int(choice)-1]] if choice in {"1", "2", "3"} else []
    )
    if not selected:
        print("Invalid choice.")
        return
    for item in selected:
        print(f"\n{item['name']}")
        print("Source / preparation:", item["source"])
        print("Uses:", item["uses"])

def main():
    while True:
        print("\n========== POLYMER IDENTIFICATION SYSTEM ==========")
        print("1. Identify a polymer")
        print("2. Display all assignment polymers")
        print("3. Identify biodegradable polymers")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            identify_polymer()
        elif choice == "2":
            show_all_polymers()
        elif choice == "3":
            biodegradable_menu()
        elif choice == "4":
            print("Program closed.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
