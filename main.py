
import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import data_manager
import analysis
import visualizer

def get_valid_date():
    
    while True:
        date_str = input("Enter Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return date_str
        except ValueError:
            print(" Invalid format. Please use YYYY-MM-DD (e.g., 2023-11-25)")

def get_valid_amount():
    while True:
        amount_str = input("Enter Amount: ₹")
        try:
            amount = float(amount_str)
            if amount < 0:
                print(" Amount cannot be negative.")
                continue
            return amount
        except ValueError:
            print(" Invalid number. Please enter a numeric value (e.g., 15.50)")

def add_expense_flow():
    print("\n--- Add New Expense ---")
    date = get_valid_date()
    category = input("Enter Category (Food, Travel, etc.): ").strip()
    description = input("Enter Description (optional): ").strip()
    amount = get_valid_amount()
    
    data_manager.add_expense(date, category, amount, description)

def view_summary_flow():
    print("\n--- Expense Summary ---")
    totals = analysis.get_total_by_category()
    grand_total = analysis.get_total_spending()
    
    if not totals:
        print(" No data available. Add some expenses first!")
        return

    print(f"{'Category':<15} | {'Total Amount':<10}")
    print("-" * 30)
    for category, amount in totals.items():
        print(f"{category:<15} | {amount:.2f}")
    print("-" * 30)
    print(f"{'GRAND TOTAL':<15} | {grand_total:.2f}")

def main():
    while True:
        print("\n==============================")
        print("   EXPENSE TRACKER MENU")
        print("==============================")
        print("1. Add New Expense")
        print("2. View Written Summary")
        print("3. Visualize: Pie Chart (Category)")
        print("4. Visualize: Trend Graph (Daily)")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            add_expense_flow()
        elif choice == '2':
            view_summary_flow()
        elif choice == '3':
            visualizer.plot_category_pie_chart()
        elif choice == '4':
            visualizer.plot_spending_trend()
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.")

if __name__ == "__main__":
    data_manager.initialize_file()
    main()