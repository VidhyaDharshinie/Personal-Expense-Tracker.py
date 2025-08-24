import json
from datetime import datetime

# ---------------- FILE HANDLING ---------------- #

FILE_NAME = "expenses.json"   # JSON file to store all expenses


def load_expenses():
    """
    Load expenses from JSON file if it exists, else return an empty list.
    - Helps in data persistence (saving data permanently).
    """
    try:
        with open(FILE_NAME, "r") as f:     # open file in read mode
            return json.load(f)             # load data into Python list
    except FileNotFoundError:
        return []   # if file does not exist, return empty list


def save_expenses(expenses):
    """
    Save the expenses list into a JSON file.
    - Converts Python list of dict into JSON and stores it.
    """
    with open(FILE_NAME, "w") as f:         # open file in write mode
        json.dump(expenses, f, indent=4)    # save data with proper formatting


# ---------------- CORE FUNCTIONS ---------------- #

def add_expense(expenses):
    """
    Add a new expense to the list.
    - User enters amount, category, and date (default = today).
    - Data is appended to list and saved in JSON file.
    """
    try:
        # Input expense details
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food/Transport/Entertainment/etc): ")
        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")

        # If user presses Enter → automatically set today's date
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")

        # Create dictionary for expense
        expense = {"amount": amount, "category": category, "date": date}

        # Add to list
        expenses.append(expense)

        # Save updated list into JSON file
        save_expenses(expenses)

        print("Expense added successfully!\n")

    except ValueError:
        # Handles wrong input (e.g., typing text instead of number)
        print("Invalid input. Please enter numbers for amount.\n")


def view_summary(expenses):
    """
    View summary of expenses.
    Options:
        1 → Total spending by category
        2 → Total overall spending
        3 → Spending over time (daily summary)
    """
    print("\n1. Total spending by category")
    print("2. Total overall spending")
    print("3. Spending over time (daily)")
    choice = input("Choose option: ")

    if choice == "1":
        # Summarize spending by category
        category = input("Enter category: ")
        total = sum(e["amount"] for e in expenses if e["category"].lower() == category.lower())
        print(f"Total spent on {category}: ₹{total}\n")

    elif choice == "2":
        # Summarize total spending
        total = sum(e["amount"] for e in expenses)
        print(f"Total overall spending: ₹{total}\n")

    elif choice == "3":
        # Summarize spending date-wise
        spending = {}
        for e in expenses:
            spending[e["date"]] = spending.get(e["date"], 0) + e["amount"]

        print("\n--- Daily Spending ---")
        for date, total in spending.items():
            print(f"{date}: ₹{total}")
        print()

    else:
        print("Invalid option\n")


# ---------------- MAIN MENU ---------------- #

def main():
    """
    Main menu function → provides options to user.
    Loops until user chooses Exit.
    """
    expenses = load_expenses()   # load data from file at start

    while True:
        print("--- Personal Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_summary(expenses)
        elif choice == "3":
            print("Exiting... Data saved. Thank you!")
            break
        else:
            print("Invalid choice\n")


# ---------------- ENTRY POINT ---------------- #

if __name__ == "__main__":
    main()   # Start program execution
