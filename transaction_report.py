customers = {}

try:
    # Read the transactions file
    with open("transactions.txt", "r") as file:
        for line in file:
            line = line.strip()

            # Skip empty lines
            if not line:
                continue

            name, amount = line.split(",")
            amount = float(amount)

            # Add the amount to the customer's total
            if name in customers:
                customers[name] += amount
            else:
                customers[name] = amount

    # Sort customers by total spend (highest first)
    sorted_customers = sorted(
        customers.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("Customer Spending Report")
    print("-" * 30)

    # Write the report to a file
    with open("report.txt", "w") as report:
        report.write("Customer Spending Report\n")
        report.write("-" * 30 + "\n")

        for name, total in sorted_customers:
            line = f"{name}: {total:.2f} ETB"
            print(line)
            report.write(line + "\n")

    print("\nReport saved to report.txt")

except FileNotFoundError:
    print("Error: transactions.txt was not found.")