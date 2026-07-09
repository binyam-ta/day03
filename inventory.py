
stock = {}

# Read stock from file
try:
    with open("stock.txt", "r") as file:
        for line in file:
            line = line.strip()

            # Skip empty lines
            if not line:
                continue

            item, qty = line.split(",")
            stock[item] = int(qty)

except FileNotFoundError:
    print("No stock file yet — starting empty.")

# Function to update stock
def adjust(item, amount):
    stock[item] = stock.get(item, 0) + amount
    print(f"{item} updated. New quantity: {stock[item]}")

# Display current inventory
print("\nCurrent Inventory")
print("-" * 30)
for item, qty in stock.items():
    print(f"{item}: {qty}")

# Example updates
adjust("Paracetamol", -5)     # Sold 5
adjust("Vitamin C", 10)       # Received 10
adjust("Aspirin", 20)         # New item

# Find low-stock items
print("\nLow Stock Items")
print("-" * 30)

low_stock = [item for item, qty in stock.items() if qty < 10]

if low_stock:
    for item in low_stock:
        print(f"{item}: {stock[item]}")
else:
    print("No low-stock items.")

# Save updated inventory
with open("stock.txt", "w") as file:
    for item, qty in stock.items():
        file.write(f"{item},{qty}\n")

print("\nInventory has been saved to stock.txt")