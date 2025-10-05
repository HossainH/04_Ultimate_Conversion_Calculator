mass_units = ['mg', 'g', 'kg', 'tonne', 'oz', 'lb', 'st']

print(f"The supported units as of version 1.0 are: {mass_units}")

# Step 2: Get a valid number from the user
while True:
    user_input = input("Enter the number of units you want to convert: ")
    try:
        amount = float(user_input)
        if amount <= 0:
            print("Please enter a positive value.")
        else:
            break
    except ValueError:
        print("That's not a number, please try again.")

# Step 3: Get a valid source unit from user
while True:
    from_unit = input(f"Enter the unit you have: ").lower()
    if from_unit in mass_units:
        break
    else:
        print(f"Invalid unit, please enter a valid mass unit listed above.")

# Step 4: Get a valid target unit from user
while True:
    to_unit = input(f"Enter the unit you want to convert into: ").lower()
    if to_unit in mass_units:
        break
    else:
        print(f"Invalid unit, please enter a valid mass unit listed above.")

# Step 5: Confirm units are in the same category (already checked above)
print(f"Ready to convert {amount} {from_unit} to {to_unit}!")

mass_math = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1,
    "tonne": 1000,
    "oz": 0.0283495,
    "lb": 0.453592,
    "st": 6.35029
}

# Step 1: convert to kilograms
amount_in_kg = amount * mass_math[from_unit]

# Step 2: convert kilograms to target unit
converted_amount = amount_in_kg / mass_math[to_unit]

print(f"{amount} {from_unit} is {converted_amount:.4f} {to_unit} (4 decimal places)")
