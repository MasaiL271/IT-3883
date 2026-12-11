# Define coin denominations and their values in cents
coin_values = {
    "penny": 1,
    "pennies": 1,
    "nickel": 5,
    "nickels": 5,
    "dime": 10,
    "dimes": 10,
    "quarter": 25,
    "quarters": 25
}

# Initialize the total
total_cents = 0
# Receive input from the user
sentence = input("Enter an amount of coins: ").lower()

# Separate the sentence into groups
groups = sentence.split(" and ")

# Process each group of coins
for group in groups:
    words = group.split()

    # Extract the quantity and coin denomination
    quantity = int(words[0])
    denomination = words[1]

    # Calculate and add the coin value to the total
    total_cents += quantity * coin_values[denomination]

# Convert cents into dollars after all groups are processed
total_dollars = total_cents / 100

# Display only the final total to two decimal places
print(f"{total_dollars:.2f}")