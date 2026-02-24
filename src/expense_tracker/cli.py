from pathlib import Path
from .storage import log_expense
from .analysis import load_expenses, summarize_expenses
from .plots import plot_expenses_by_category, plot_monthly_trends
from .utils import validate_date, validate_amount

DEFAULT_CSV = Path("data/expenses.csv")

def run():
    print("Welcome to the Expense Tracker!")

    while True:
        print("\nOptions:")
        print("1. Log an Expense")
        print("2. View Expense Summary")
        print("3. Plot Expenses by Category")
        print("4. Plot Monthly Trends")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                date = validate_date(input("Enter date (YYYY-MM-DD): ").strip())
                category = input("Enter category: ").strip()
                amount = validate_amount(input("Enter amount: ").strip())
                description = input("Enter description: ").strip()

                log_expense(DEFAULT_CSV, date, category, amount, description)
                print("Expense logged successfully!")
            except Exception as e:
                print(f"Erreur: {e}")

        elif choice == "2":
            df = load_expenses(DEFAULT_CSV)
            summary = summarize_expenses(df)
            print("\nExpense Summary:")
            print(summary if not summary.empty else "Aucune dépense.")

        elif choice == "3":
            df = load_expenses(DEFAULT_CSV)
            plot_expenses_by_category(df)

        elif choice == "4":
            df = load_expenses(DEFAULT_CSV)
            plot_monthly_trends(df)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")