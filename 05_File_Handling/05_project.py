
import json
from datetime import datetime


# ---------------- Expenses Class ----------------

class Expenses:

    def __init__(self, amount, category, note):
        self.amount = amount
        self.category = category
        self.note = note
        self.date = datetime.now().strftime("%Y-%m-%d")

    # Convert expense object into dictionary
    def to_dict(self):
        return self.__dict__


# ---------------- ExpensesManager Class ----------------

class ExpensesManager:

    FILE = '05_File_Handling/expenses.json'

    def __init__(self):
        # Try to read existing expenses from JSON file
        try:
            with open(self.FILE, 'r') as f:
                self.expenses = json.load(f)

        # If file does not exist, create an empty list
        except FileNotFoundError:
            self.expenses = []

    # Add a new expense
    def add_expense(self, expense):
        self.expenses.append(expense.to_dict())
        self.save_expenses()

    # Display all expenses
    def view_expenses(self):
        for exp in self.expenses:
            print(exp)

    # Display expenses of a particular category
    def filter_by_category(self, category):
        for exp in self.expenses:
            if exp['category'].lower() == category.lower():
                print(exp)

    # Calculate total expenses
    def total_expenses(self):
        total = sum(exp['amount'] for exp in self.expenses)
        print(f"Total Expenses: {total}")

    # Calculate expenses for a particular month
    def monthly_expenses(self, month):
        total = 0

        for exp in self.expenses:
            # Extract month from YYYY-MM-DD date
            if exp['date'][5:7] == month:
                total += exp['amount']

        return total

    # Save expenses into JSON file
    def save_expenses(self):
        with open(self.FILE, 'w') as f:
            json.dump(self.expenses, f, indent=4)


# ---------------- Main Program ----------------

em = ExpensesManager()

# Add expenses
em.add_expense(Expenses(100, 'Food', 'Lunch'))
em.add_expense(Expenses(50, 'Transport', 'Bus fare'))
em.add_expense(Expenses(200, 'Food', 'Dinner'))
em.add_expense(Expenses(150, 'Entertainment', 'Movie'))
em.add_expense(Expenses(300, 'Shopping', 'Clothes'))


# Display all expenses
print("\nAll Expenses:")
em.view_expenses()


# Filter Food expenses
print("\nFood Expenses:")
em.filter_by_category('Food')


# Display total expenses
print("\nTotal Expenses:")
em.total_expenses()


# Display monthly expenses
print("\nMonthly Expenses:")
print(em.monthly_expenses('10'))
