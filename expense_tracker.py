def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (Food, Travel, etc): ")
    description = input("Enter description: ")

    with open("expenses.txt", "a") as file:
        file.write(f"{amount},{category},{description}\n")

    print("Expense added successfully!\n")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        if not expenses:
            print("No expenses found.\n")
            return

        print("\n--- Expense List ---")
        for expense in expenses:
            amount, category, description = expense.strip().split(",")
            print(f"Amount: ₹{amount} | Category: {category} | Description: {description}")
        print()

    except FileNotFoundError:
        print("No expenses file found.\n")


def total_expense():
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                amount = float(line.split(",")[0])
                total += amount

        print(f"\nTotal Expense: ₹{total}\n")

    except FileNotFoundError:
        print("No expenses found.\n")


def main():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expense")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.\n")


main()
