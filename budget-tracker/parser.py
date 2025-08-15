import csv
import os
from datetime import datetime
import config 


def init_csv(csv_path='data/expenses.csv'):
    # Initialize CSV file with headers if it doesn't exsit.
    if not os.path.exists('data'):
        os.makedirs('data')
    if not os.path.exists(csv_path):
        try:
            with open(csv_path, 'w', newline='')as f:
                writer = csv.writer(f)
                writer.writerow(['Date', 'Category', 'Amount', 'Description'])
        except IOError as e:
            print(f"Error creating CSV file: {e}")


def add_expenses(date, category, amount, description, csv_path='data/expenses.csv'):
    # Add a new expenses to the CSV file with validation.
    try:
        #Validates inputs
        datetime.strptime(date, '%Y-%m-%d')  #Validate date format
        if not isinstance(amount, (int, float)) or amount < 0:
            raise ValueError("Amount must be a non-negative number")
        if category not in config.VALID_CATEGORIES:
            raise ValueError(f"Category must be one of {config.VALID_CATEGORIES}")
        

        # Append to CSV
        with open(csv_path, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([date, category, amount, description])
        return True
    except (ValueError, IOError) as e:
        print(f"Error adding expense: {e}")
        return False
    

def read_expenses(csv_path='data/expenses.csv'):
    #Read expenses from the CSV file.
    expenses = []
    init_csv(csv_path)  # Ensures CSV exists
    try:
        with open(csv_path, 'r', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    expenses.append({
                        'date': datetime.strptime(row['Date'], '%Y-%m-%d'),
                        'category': row['Category'],
                        'amount': float(row['Amount']),
                        'description': row['Description']
                    })
                except (ValueError, KeyError) as e:
                    print(f"Skipping invalid row:{row}, Error: {e}")
        return expenses
    except FileNotFoundError:
        print(f"Error: File {csv_path} not found.")
        return []
    except IOError as e:
        print(f"Error reading CSV file: {e}")
        return []
