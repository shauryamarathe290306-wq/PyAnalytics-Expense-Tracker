
import csv


def load_expenses(path):
    expenses = []

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses


def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


def totals_by_category(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


def biggest_expense(expenses):
    biggest = expenses[0]

    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense

    return biggest


def main():
    expense_data = load_expenses("data/expenses.csv")

    while True:
        print("\n===== PyAnalytics Expense Tracker =====")
        print("1. Show all expenses")
        print("2. Show totals by category")
        print("3. Show biggest expense")
        print("4. Quit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            print("\nAll Expenses:")

            for expense in expense_data:
                print(
                    f'{expense["date"]} | '
                    f'{expense["category"]:<15} | '
                    f'{expense["description"]:<20} | '
                    f'₹{expense["amount"]:.2f}'
                )

        elif choice == "2":
            print("\nExpenses by category:")

            category_totals = totals_by_category(expense_data)

            for category, amount in category_totals.items():
                print(f"{category:<15} ₹{amount:>8.2f}")

        elif choice == "3":
            biggest = biggest_expense(expense_data)

            print("\nBiggest Expense:")
            print("Description:", biggest["description"])
            print("Category:", biggest["category"])
            print("Amount: ₹", biggest["amount"])
            print("Date:", biggest["date"])

        elif choice == "4":
            print("Thank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
