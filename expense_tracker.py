import os

FILENAME = "expenses.txt"

def load_expenses():
    expenses = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            for line in file:
                date, category, amount, note = line.strip().split(",")
                expenses.append({"date": date, "category": category, "amount": float(amount), "note": note})
    return expenses

def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        for e in expenses:
            file.write(f"{e['date']},{e['category']},{e['amount']},{e['note']}\n")

def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    note = input("Enter note: ")
    expenses.append({"date": date, "category": category, "amount": amount, "note": note})
    save_expenses(expenses)
    print("✅ Expense added successfully!\n")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return
    print("\n--- All Expenses ---")
    for e in expenses:
        print(f"{e['date']} | {e['category']} | ₹{e['amount']} | {e['note']}")
    print()

def total_expenses(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"💰 Total expenses: ₹{total}\n")

def main():
    expenses = load_expenses()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expenses(expenses)
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid option, try again.\n")

if __name__ == "__main__":
    main()
