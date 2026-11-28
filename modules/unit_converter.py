
class UnitConverter:

    # Length conversion factors (base unit: meter)
    LENGTH_UNITS = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "mm": 0.001
    }

    # Weight conversion factors (base unit: kilogram)
    WEIGHT_UNITS = {
        "kg": 1,
        "g": 0.001,
        "mg": 0.000001
    }

    def convert_length(self, value, from_unit, to_unit):

        value_in_meters = value * self.LENGTH_UNITS[from_unit]

        result = value_in_meters / self.LENGTH_UNITS[to_unit]

        return result

    def convert_weight(self, value, from_unit, to_unit):

        value_in_kg = value * self.WEIGHT_UNITS[from_unit]

        result = value_in_kg / self.WEIGHT_UNITS[to_unit]

        return result

    def convert_temperature(self, value, from_unit, to_unit):

        # Convert everything into Celsius first

        if from_unit == "C":
            celsius = value

        elif from_unit == "F":
            celsius = (value - 32) * 5 / 9

        elif from_unit == "K":
            celsius = value - 273.15

        else:
            raise ValueError("Invalid temperature unit!")

        # Convert Celsius into target unit

        if to_unit == "C":
            return celsius

        elif to_unit == "F":
            return (celsius * 9 / 5) + 32

        elif to_unit == "K":
            return celsius + 273.15

        else:
            raise ValueError("Invalid temperature unit!")

    def converter_menu(self):

        while True:

            print("\n===== UNIT CONVERTER =====")
            print("1. Length Conversion")
            print("2. Weight Conversion")
            print("3. Temperature Conversion")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "4":
                print("Returning to Main Menu...")
                break

            try:

                if choice == "1":

                    print("Available units: km, m, cm, mm")

                    value = float(input("Enter value: "))
                    from_unit = input("Convert from: ").strip().lower()
                    to_unit = input("Convert to: ").strip().lower()

                    if from_unit not in self.LENGTH_UNITS:
                        print("Invalid source unit!")
                        continue

                    if to_unit not in self.LENGTH_UNITS:
                        print("Invalid target unit!")
                        continue

                    result = self.convert_length(
                        value, from_unit, to_unit
                    )

                elif choice == "2":

                    print("Available units: kg, g, mg")

                    value = float(input("Enter value: "))
                    from_unit = input("Convert from: ").strip().lower()
                    to_unit = input("Convert to: ").strip().lower()

                    if from_unit not in self.WEIGHT_UNITS:
                        print("Invalid source unit!")
                        continue

                    if to_unit not in self.WEIGHT_UNITS:
                        print("Invalid target unit!")
                        continue

                    result = self.convert_weight(
                        value, from_unit, to_unit
                    )

                elif choice == "3":

                    print("Available units: C, F, K")

                    value = float(input("Enter temperature: "))
                    from_unit = input("Convert from: ").strip().upper()
                    to_unit = input("Convert to: ").strip().upper()

                    if from_unit not in ["C", "F", "K"]:
                        print("Invalid source unit!")
                        continue

                    if to_unit not in ["C", "F", "K"]:
                        print("Invalid target unit!")
                        continue

                    result = self.convert_temperature(
                        value, from_unit, to_unit
                    )

                else:
                    print("Invalid choice!")
                    continue

                print(f"Conversion Result: {result:.2f}")

            except ValueError:
                print("Please enter a valid numeric value!")


if __name__ == "__main__":

    converter = UnitConverter()
    converter.converter_menu()
