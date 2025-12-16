# Hotel Menu Ordering System

menu = {
    'pizza': 12.99,
    'burger': 8.99,
    'salad': 7.99,
    'pasta': 10.99,
    'dessert': 5.99,
    'coffee': 2.99,
}

print("=" * 35)
print("   PYTHON RESTAURANT")
print("=" * 35)

print("\nMENU:")
for item, price in menu.items():
    print(f"{item} - ${price:.2f}")

order = {}
total_bill = 0.0

while True:
    item = input("\nEnter item (or type 'done' to finish): ").lower()

    if item == 'done':
        break

    if item in menu:
        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            order[item] = order.get(item, 0) + quantity
            cost = menu[item] * quantity
            total_bill += cost

            print(f"Added {quantity} {item}(s). Subtotal: ${cost:.2f}")

        except ValueError:
            print("Please enter a valid number.")
    else:
        print("Item not available.")

# Final Bill
print("\n" + "=" * 35)
print("FINAL BILL")
print("=" * 35)

if order:
    for item, qty in order.items():
        price = menu[item]
        print(f"{item} x {qty} = ${price * qty:.2f}")

    print("-" * 35)
    print(f"Total Amount: ${total_bill:.2f}")
else:
    print("No items ordered.")

print("Thank you! Visit again.")
