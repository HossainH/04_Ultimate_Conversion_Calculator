# Step 1: Define supported time units
time_units = ['seconds', 'minutes', 'hours', 'days']

print(f"The supported time units as of version 1.0 are: {time_units}")

# Step 2: Get a valid number from the user
while True:
    user_input = input("Enter the amount of time you want to convert: ")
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
    if from_unit in time_units:
        break
    else:
        print(f"Invalid unit, please enter a valid time unit listed above.")

# Step 4: Get a valid target unit from user
while True:
    to_unit = input(f"Enter the unit you want to convert into: ").lower()
    if to_unit in time_units:
        break
    else:
        print(f"Invalid unit, please enter a valid time unit listed above.")

# Step 5: Confirm units are in the same category (already checked above)
print(f"Ready to convert {amount} {from_unit} to {to_unit}!")

# Conversion factors to seconds
time_math = {
    'seconds': 1,
    'minutes': 60,
    'hours': 3600,
    'days': 86400
}

# Step 1: convert to seconds
amount_in_seconds = amount * time_math[from_unit]

# Step 2: convert seconds to target unit
converted_amount = amount_in_seconds / time_math[to_unit]

print(f"{amount} {from_unit} is {converted_amount:.4f} {to_unit} (4 decimal places)")
