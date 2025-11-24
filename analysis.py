import pandas as pd
from data_manager import FILE_PATH, initialize_file

def get_expenses_dataframe():
    """
      Loads the CSV data into a Pandas DataFrame.
    Pandas makes it very easy to group and sum data.
    """
    initialize_file()
    try:
        # Read CSV, telling Pandas that 'Date' is a date
        df = pd.read_csv(FILE_PATH, parse_dates=['Date'])
        return df
    except Exception as e:
        print(f"Error loading dataframe: {e}")
        return pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])

def get_total_by_category():
    """
    Returns a summary of spending by category.
    Example Output: {'Food': 24.0, 'Travel': 20.0}
    """
    df = get_expenses_dataframe()
    
    if df.empty:
        return {}
        
    # Group by 'Category' and sum the 'Amount' column
    summary = df.groupby('Category')['Amount'].sum()
    
    # Convert to a standard dictionary
    return summary.to_dict()

def get_total_spending():
    """
    Returns the total amount of money spent across all categories.
    """
    df = get_expenses_dataframe()
    if df.empty:
        return 0.0
    return df['Amount'].sum()

# --- Test Block ---
if __name__ == "__main__":
    print("Total by Category:", get_total_by_category())
    print("Total Spent:", get_total_spending())