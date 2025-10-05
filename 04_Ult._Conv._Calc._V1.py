def statement_generator(statement, decoration):
    '''Prints a decorated heading with the statement in the middle and decorations on both sides'''
    print(f"\n{decoration * 5} {statement} {decoration * 5}")

def instructions():
    '''Displays instructions to the user about how the program works'''
    statement_generator("Instructions", "-")  # Prints "Instructions" decorated with "-"
    print('''  
  Instructions:
- Thank you for viewing the instructions to use this program to its full capabilities
- This program allows you to convert between three types of units as of version 1.0: Distance, Time and Mass.
- First, you should select which type of unit you want to convert from and to. The valid list is written in the line above.
- Once selected, it will direct you to the relevant dictionaries, which will contain the instructions for that specific dictionary
  (As this program is still in version 1.0, the instructions may be quite vague, feedback is appreciated.)
  
- When you enter the relevant dictionary, first it asks for the amount (rather than the unit), you shall respond with a number
  for example, if you have 12cm, write "12"
- Then it will ask for the unit, in 12cm, "centimetres" is your unit
- Then it will ask for the unit you want to convert to, for example "meters" and thats it!
    ''')

# Conversion functions
def convert_mass():
    mass_units = ['mg', 'g', 'kg', 'tonne', 'oz', 'lb', 'st']
    print(f"The supported mass units as of version 1.0 are: {mass_units}")

    # Get a valid number from the user
    while True:
        user_input = input("Enter the amount of mass to convert: ")
        try:
            amount = float(user_input)
            if amount <= 0:
                print("Please enter a positive value.")
            else:
                break
        except ValueError:
            print("That's not a number, please try again.")

    # Get valid source and target units
    from_unit = get_valid_unit(mass_units, "Enter the unit you have: ")
    to_unit = get_valid_unit(mass_units, "Enter the unit you want to convert into: ")

    # Conversion logic
    mass_math = {
        "mg": 0.000001,
        "g": 0.001,
        "kg": 1,
        "tonne": 1000,
        "oz": 0.0283495,
        "lb": 0.453592,
        "st": 6.35029
    }
    amount_in_kg = amount * mass_math[from_unit]
    converted_amount = amount_in_kg / mass_math[to_unit]
    print(f"{amount} {from_unit} is {converted_amount:.4f} {to_unit} (4 decimal places)")

def convert_time():
    time_units = ['sec', 'min', 'hr', 'days']
    print(f"The supported time units as of version 1.0 are: {time_units}")

    # Get a valid number from the user
    while True:
        user_input = input("Enter the amount of time to convert: ")
        try:
            amount = float(user_input)
            if amount <= 0:
                print("Please enter a positive value.")
            else:
                break
        except ValueError:
            print("That's not a number, please try again.")

    # Get valid source and target units
    from_unit = get_valid_unit(time_units, "Enter the unit you have: ")
    to_unit = get_valid_unit(time_units, "Enter the unit you want to convert into: ")

    # Conversion logic
    time_math = {
        'sec': 1,
        'min': 60,
        'hr': 3600,
        'days': 86400
    }
    amount_in_seconds = amount * time_math[from_unit]
    converted_amount = amount_in_seconds / time_math[to_unit]
    print(f"{amount} {from_unit} is {converted_amount:.4f} {to_unit} (4 decimal places)")

def convert_distance():
    distance_units = ['mm', 'cm', 'm', 'km', "mile", "yard", "foot", "inch"]
    print(f"The supported distance units as of version 1.0 are: {distance_units}")

    # Get a valid number from the user
    while True:
        user_input = input("Enter the amount of distance to convert: ")
        try:
            amount = float(user_input)
            if amount <= 0:
                print("Please enter a positive value.")
            else:
                break
        except ValueError:
            print("That's not a number, please try again.")

    # Get valid source and target units
    from_unit = get_valid_unit(distance_units, "Enter the unit you have: ")
    to_unit = get_valid_unit(distance_units, "Enter the unit you want to convert into: ")

    # Conversion logic
    distance_math = {
        "mm": 0.001,
        "cm": 0.01,
        "m":  1,
        "km": 1000,
        "mile": 1609.344,
        "yard": 0.9144,
        "foot": 0.3048,
        "inch": 0.0254
    }
    amount_in_meters = amount * distance_math[from_unit]
    converted_amount = amount_in_meters / distance_math[to_unit]
    print(f"{amount} {from_unit} is {converted_amount:.4f} {to_unit} (4 decimal places)")

def get_valid_unit(valid_units, prompt):
    while True:
        unit = input(prompt).lower()
        if unit in valid_units:
            return unit
        else:
            print(f"Invalid unit. Please enter one of the valid units: {valid_units}")

# Main Program
def main():
    statement_generator("Welcome to the Unit Converter", "=")
    while True:
        statement_generator("Menu", "*")
        print("1. Unit Conversion\n2. Instructions\n3. Exit")
        statement_generator("<>", "=")
        choice = input("Choose an option: ")

        if choice == '1':
            statement_generator("Unit Conversion", "-")
            print("1. Mass\n2. Time\n3. Distance")
            conversion_choice = input("Choose a unit type to convert (1-3): ")
            if conversion_choice == '1':
                convert_mass()
            elif conversion_choice == '2':
                convert_time()
            elif conversion_choice == '3':
                convert_distance()
            else:
                print("Invalid choice, please try again.")
        elif choice == '2':
            instructions()
        elif choice == '3':
            statement_generator("Thanks for using the program. Goodbye!", "<>")
            break
        else:
            print("Invalid choice, please try again.")


main()
