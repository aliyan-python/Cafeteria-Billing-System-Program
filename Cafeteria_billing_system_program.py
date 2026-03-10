# Cafeteria Billing System
# Objective: Simulate a cafeteria billing system where a user can order multiple items,Calculate total bill and show detailed receipt.

print("Welcome to the Cafeteria")
print("------------------------")

# Menu items with prices
menu = {
    "Burger": 5,
    "Pizza": 8,
    "Fries": 4,
    "Coffee": 3,
    "Tea": 2
}

# Display menu
print("Menu:")
for item, price in menu.items():
    print(f"{item}: {price}")

print("------------------------")

# Initialize order dictionary
order = {}

while True:
    item_name = input("Enter the item you want to order: ").title()

    if item_name not in menu:
        print("Sorry, we don't have that item.")
        continue

    quantity = int(input(f"How many {item_name}s do you want? "))

    # Add item to order
    if item_name in order:
        order[item_name] += quantity
    else:
        order[item_name] = quantity

    more = input("Do you want to order more items? (y/n): ").lower()
    if more != 'y':
        break

# Calculate total bill
print()
print("Your Receipt")
print("------------------------")
total_bill = 0
for item, qty in order.items():
    price = menu[item] * qty
    total_bill += price
    print(f"{item} x {qty} = {price}")

print("------------------------")
print(f"Total Bill: {total_bill}")
print("Thank you for visiting the cafeteria!")
