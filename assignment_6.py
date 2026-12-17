# BT-101 Engineering Chemistry - Programming Assignment No. 6
# Wavelength to Frequency and Wavenumber Conversion (IR Spectroscopy)

def convert_wavelength(wavelength_um):
    # Convert micrometres (um) to metres (m) and centimetres (cm)
    # 1 um = 10^-6 m = 10^-4 cm
    wavelength_m = wavelength_um * 1e-6
    wavelength_cm = wavelength_um * 1e-4

    # Speed of light (c)
    c_m_per_s = 3.0e8        # in m/s

    # Formulas:
    # Frequency: nu = c / lambda
    # Wavenumber: nu_bar = 1 / lambda (commonly expressed in cm^-1)
    frequency_hz = c_m_per_s / wavelength_m
    wavenumber_cm_inv = 1.0 / wavelength_cm
    wavenumber_m_inv = 1.0 / wavelength_m

    return frequency_hz, wavenumber_cm_inv, wavenumber_m_inv


def main():
    print("=== IR Spectroscopy: Wavelength to Frequency & Wavenumber ===")
    try:
        wavelength_um = float(input("Enter wavelength in micrometres (um): "))
        if wavelength_um <= 0:
            print("Error: Wavelength must be a positive number.")
            return

        freq_hz, wn_cm, wn_m = convert_wavelength(wavelength_um)

        print("\n--- Results ---")
        print(f"Input Wavelength : {wavelength_um} um ({wavelength_um * 1e-6:.3e} m)")
        print(f"Frequency (nu)   : {freq_hz:.4e} Hz (s^-1)")
        print(f"Wavenumber (nu~) : {wn_cm:.2f} cm^-1 ({wn_m:.2e} m^-1)")

    except ValueError:
        print("Error: Please enter a valid numeric value.")


if __name__ == "__main__":
    main()
