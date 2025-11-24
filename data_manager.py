
import csv
import os

DATA_DIR = 'data'
FILE_PATH = os.path.join(DATA_DIR, 'expenses.csv')

def initialize_file():
   
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    if not os.path.exists(FILE_PATH):
        print(f"Creating new data file at {FILE_PATH}...")
        with open(FILE_PATH, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense(date, category, amount, description):
    
    initialize_file()
    
    try:
        with open(FILE_PATH, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])
        print("✅ Saved: {category} - ₹{amount}")
        return True
    except Exception as e:
        print(" Error saving data: {e}")
        return False

def get_all_expenses():
  
    initialize_file()
    expenses = []
    
    try:
        with open(FILE_PATH, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
               
                row['Amount'] = float(row['Amount']) 
                expenses.append(row)
    except Exception as e:
        print("Error reading data: {e}")
        
    return expenses

if __name__ == "__main__":
   
    add_expense("2025-10-01", "Food", 50.50, "Lunch")
    add_expense("2025-10-02", "Travel", 100.00, "cab")
    add_expense("2025-10-05", "Food", 20.50, "Coffee")
    
    data = get_all_expenses()
    print("\nCurrent Data in CSV:")
    print(data)