"""Smart Unit Converter: length, weight, and temperature conversions."""

LENGTH_TO_METERS = {
    "km": 1000.0,
    "m": 1.0,
    "cm": 0.01,
    "inch": 0.0254,
}

WEIGHT_TO_KG = {
    "kg": 1.0,
    "g": 0.001,
    "lb": 0.45359237,
}

TEMPERATURE_UNITS = {"C", "F", "K"}


def convert_length(value, from_unit, to_unit):
    """Convert a length value between km, m, cm, and inch."""
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    if from_unit not in LENGTH_TO_METERS or to_unit not in LENGTH_TO_METERS:
        raise ValueError("Unknown length unit. Use km, m, cm, or inch.")
    return value * LENGTH_TO_METERS[from_unit] / LENGTH_TO_METERS[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert a weight value between kg, g, and lb."""
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    if from_unit not in WEIGHT_TO_KG or to_unit not in WEIGHT_TO_KG:
        raise ValueError("Unknown weight unit. Use kg, g, or lb.")
    return value * WEIGHT_TO_KG[from_unit] / WEIGHT_TO_KG[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius (C), Fahrenheit (F), and Kelvin (K)."""
    from_unit = from_unit.upper()
    to_unit = to_unit.upper()
    if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
        raise ValueError("Unknown temperature unit. Use C, F, or K.")

    # Convert the input to Kelvin first so absolute-zero validation is consistent.
    if from_unit == "C":
        kelvin = value + 273.15
    elif from_unit == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    else:
        kelvin = value

    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero (0 K).")

    if to_unit == "K":
        return kelvin
    if to_unit == "C":
        return kelvin - 273.15
    return (kelvin - 273.15) * 9 / 5 + 32


def read_number(prompt):
    """Keep asking until the user enters a valid numeric value."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number (for example, 12 or 3.5).")


def run_converter():
    """Run the interactive command-line unit converter."""
    categories = {
        "1": ("Length", convert_length),
        "2": ("Weight", convert_weight),
        "3": ("Temperature", convert_temperature),
    }

    while True:
        print("\n=== Smart Unit Converter ===")
        print("1. Length (km, m, cm, inch)")
        print("2. Weight (kg, g, lb)")
        print("3. Temperature (C, F, K)")
        print("4. Quit")

        choice = input("Choose a category (1-4): ").strip()
        if choice == "4":
            print("Thanks for using Smart Unit Converter!")
            break
        if choice not in categories:
            print("Invalid menu choice. Please choose 1, 2, 3, or 4.")
            continue

        category, conversion_function = categories[choice]
        value = read_number("Enter the value to convert: ")
        from_unit = input("Convert from unit: ").strip()
        to_unit = input("Convert to unit: ").strip()

        try:
            result = conversion_function(value, from_unit, to_unit)
            print(f"{value:g} {from_unit} = {result:.6g} {to_unit}")
        except ValueError as error:
            print(f"Conversion error: {error}")

        again = input("Would you like to convert again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for using Smart Unit Converter!")
            break


if __name__ == "__main__":
    run_converter()
