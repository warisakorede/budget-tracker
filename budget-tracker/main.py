"""
main.py
Budget Tracker
-------------
This program is a budget tracking tool that allows users to:
- Add and categorize expenses
- Set and manage budget goals interactively
- Generate financial reports, including monthly summaries and variance analysis
- Export reports to PDF
Usage: Run the script and use command-line arguments (e.g., --export-pdf) for additional functionality.
"""
import argparse
import config
from parser import init_csv, add_expenses, read_expenses
from analyzer import categorize_expense, monthly_summary, yearly_summary, trend_analysis, budget_variance
from report import generate_report, export_to_pdf

def set_budget_goals():
    # Allow user to set or update budget goals interactively.
    budget_goals = config.DEFAULT_BUDGET_GOALS.copy()
    print('\nSet Budget Goals (press Enter to keep default, or input new amount)')
    for cat in config.VALID_CATEGORIES:
        default = budget_goals.get(cat, 0)
        user_input = input(f'Budget for {cat} (default ${default:,.2f}): ').strip()
        if user_input:
            try:
                budget_goals[cat] = float(user_input)
            except ValueError:
                print(f'Invalid input for {cat}. Using default: ${default:,.2f}')
    return budget_goals

def add_new_expenses():
    # Prompt user to input multiple new expenses.
    expenses_added = False
    while True:
        print('\nEnter New Expense (or type "done" to finish)')
        date = input('Date (YYYY-MM-DD): ').strip()
        if date.lower() == 'done':
            break
        category = input(f'Category {config.VALID_CATEGORIES}: ').strip()
        amount = input('Amount ($): ').strip()
        description = input('Description: ').strip()

        try:
            amount = float(amount)
            if add_expenses(date, category, amount, description):
                print('Expense added successfully!')
                expenses_added = True
            else:
                print('Failed to add expense.')
        except ValueError as e:
            print(f'Error: {e}')
        except Exception as e:
            print(f'Unexpected error: {e}')
    return expenses_added

def display_report_menu(expenses, categories, budget_goals):
    # Interactive menu for report selection.
    while True:
        print('\nSelect a report to generate:')
        print('1. Monthly Summary')
        print('2. Yearly Summary')
        print('3. Trend Analysis')
        print('4. Budget Variance')
        print('5. Export Variance to PDF')
        print('6. Back to Main Menu')
        choice = input('Enter choice (1-6): ').strip()

        if choice == '1':
            print('\n----- Monthly Summary -----')
            for month, total in monthly_summary(expenses).items():
                print(f'{month}: ${total:,.2f}')
        elif choice == '2':
            print('\n----- Yearly Summary -----')
            for year, total in yearly_summary(expenses).items():
                print(f'{year}: ${total:,.2f}')
        elif choice == '3':
            print('\n----- Trend Analysis -----')
            trends = trend_analysis(expenses)
            if trends:
                for trend in trends:
                    print(f'{trend["month"]}: Change = ${trend["change"]:,.2f}, ({trend["percent_change"]}%)')
            else:
                print('Not enough data for trend analysis.')
        elif choice == '4':
            print('\n----- Budget Variance -----')
            variance = budget_variance(categories, budget_goals)
            for cat, stats in variance.items():
                print(f'{cat}: Spent ${stats["spent"]:,.2f}, Budget ${stats["budget"]:,.2f}, Diff ${stats["difference"]:,.2f}')
            print('\n----- Recommendations ----')
            for suggestion in generate_report(variance):
                print(f'-{suggestion}')
        elif choice == '5' and 'variance' in locals():
            export_to_pdf(variance)
            print('Variance exported to PDF.')
        elif choice == '6':
            break
        else:
            print('Invalid choice. Please enter a number 1-6.')

def main():
    init_csv()
    expenses = read_expenses()
    if not expenses:
        print('No expenses found. Adding default expense...')
        add_expenses("2025-07-27", "Food", 50.0, "Lunch")
        expenses = read_expenses()

    budget_goals = config.DEFAULT_BUDGET_GOALS
    categories = categorize_expense(expenses)

    while True:
        print('\nBudget Tracker Menu:')
        print('1. Set Budget Goals')
        print('2. Add Expenses')
        print('3. View Reports')
        print('4. Exit')
        choice = input('Enter choice (1-4): ').strip()

        if choice == '1':
            budget_goals = set_budget_goals()
        elif choice == '2':
            add_new_expenses()
            expenses = read_expenses()  # Reload expenses
            categories = categorize_expense(expenses)
        elif choice == '3':
            display_report_menu(expenses, categories, budget_goals)
        elif choice == '4':
            print('Exiting Budget Tracker. Goodbye!')
            break
        else:
            print('Invalid choice. Please enter a number 1-4.')

if __name__ == '__main__':
    main()