import csv

# Variables
total_expenses = 0
category_totals = {}

biggest_amount = 0
biggest_item = "None"

valid_rows = 0
invalid_rows = 0

# Read CSV file
with open("expenses.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        try:
            # Read values
            category = row["Category"].strip()
            description = row["Description"].strip()
            amount = float(row["Amount"])

            # Check for invalid data
            if not category or not description or amount < 0:
                raise ValueError("Invalid expense")

            # Calculate total
            total_expenses += amount

            # Calculate category totals
            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

            # Find biggest expense
            if amount > biggest_amount:
                biggest_amount = amount
                biggest_item = description

            valid_rows += 1

        except (ValueError, TypeError, KeyError, AttributeError):

            invalid_rows += 1

            print("Skipping invalid row:", row)


# Display results
print("\n========== EXPENSE REPORT ==========")

print("\nTotal Expenses: Rs.", total_expenses)

print("\nExpenses by Category:")

for category, amount in category_totals.items():
    print(category, ": Rs.", amount)

print("\nBiggest Expense:")
print(biggest_item, ": Rs.", biggest_amount)

print("\nValid Rows:", valid_rows)
print("Invalid Rows:", invalid_rows)

print("\n====================================")
import matplotlib.pyplot as plt

# Get category names and amounts
categories = list(category_totals.keys())

amounts = list(category_totals.values())

# Create bar chart
plt.bar(categories, amounts)

# Add labels
plt.xlabel("Expense Category")

plt.ylabel("Amount Spent (Rs.)")

plt.title("Monthly Expense Tracker - January 2027")

# Adjust layout
plt.tight_layout()

# Display chart
plt.show()