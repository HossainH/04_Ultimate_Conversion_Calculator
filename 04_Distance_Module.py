distance_units = ['mm', 'cm', 'm', 'km', "mile", "yard", "foot", "inch"]  # Changed to "inch" for consistency

print(f"The supported units as of version 1.0 are: {distance_units}")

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
    from_unit = input(f"Enter the unit you have (e.g., mm, cm, m, km, mile, yard, foot, inch): ").lower()
    if from_unit in distance_units:
        break
    else:
        print(f"Invalid unit, please enter a valid distance unit listed above.")

# Step 4: Get a valid target unit from user
while True:
    to_unit = input(f"Enter the unit you want to convert into (e.g., mm, cm, m, km, mile, yard, foot, inch): ").lower()
    if to_unit in distance_units:
        break
    else:
        print(f"Invalid unit, please enter a valid distance unit listed above.")

# Step 5: Confirm units are in the same category (already checked above)
print(f"Ready to convert {amount} {from_unit} to {to_unit}!")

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

# Step 1: convert to meters
amount_in_meters = amount * distance_math[from_unit]

# Step 2: convert meters to target unit
converted_amount = amount_in_meters / distance_math[to_unit]

print(f"{amount} {from_unit} is {converted_amount:.4f} {to_unit} (4 decimal places)")
