# Bill Generation System for Supermarket using Python

print("=" * 50)
print("        WELCOME TO SUPERMARKET")
print("=" * 50)

items = []
prices = []
quantities = []

while True:
    item_name = input("Enter item name (or 'done' to finish): ")
    if item_name.lower() == "done":
        break

    price = float(input("Enter price of item: "))
    quantity = int(input("Enter quantity: "))

    items.append(item_name)
    prices.append(price)
    quantities.append(quantity)

print("\n" + "=" * 60)
print("                 SUPERMARKET BILL")
print("=" * 60)
print("Item Name\tPrice\tQuantity\tTotal")
print("-" * 60)

subtotal = 0

for i in range(len(items)):
    item_total = prices[i] * quantities[i]
    subtotal += item_total
    print(f"{items[i]:10}\t{prices[i]:.2f}\t{quantities[i]}\t\t{item_total:.2f}")

gst = subtotal * 0.05  # 5% GST
final_amount = subtotal + gst

print("-" * 60)
print(f"Subtotal:\t\t\t\t{subtotal:.2f}")
print(f"GST (5%):\t\t\t\t{gst:.2f}")
print("=" * 60)
print(f"Final Amount:\t\t\t\t{final_amount:.2f}")
print("=" * 60)
print("           THANK YOU! VISIT AGAIN 😊")


