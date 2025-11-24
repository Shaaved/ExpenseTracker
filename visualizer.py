
import matplotlib.pyplot as plt
import analysis  # Importing our Step 4 module

def plot_category_pie_chart():
    """
    Generates a Pie Chart showing where your money is going.
    Fetches data directly from the analysis module.
    """
    # 1. Get the data
    data = analysis.get_total_by_category()
    
    if not data:
        print("⚠️ No data to visualize yet! Add some expenses first.")
        return

    # 2. Prepare data for plotting
    categories = list(data.keys())
    amounts = list(data.values())

    # 3. Create the Pie Chart
    plt.figure(figsize=(8, 8))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
    
    plt.title('Expense Distribution by Category')
    
    # 4. Show the plot
    print("Opening Pie Chart...")
    plt.show()

def plot_spending_trend():
    """
    Generates a Bar Chart showing total spending per day.
    """
    # 1. Get the raw dataframe
    df = analysis.get_expenses_dataframe()
    
    if df.empty:
        print("⚠️ No data to visualize.")
        return

    # 2. Group by Date to see daily totals
    # We group by 'Date' and sum the 'Amount'
    daily_spending = df.groupby('Date')['Amount'].sum()

    # 3. Create the Bar Chart
    plt.figure(figsize=(10, 6))
    daily_spending.plot(kind='bar', color='skyblue', edgecolor='black')
    
    plt.title('Daily Spending Trend')
    plt.xlabel('Date')
    plt.ylabel('Total Amount (₹)')
    plt.xticks(rotation=45)
    plt.tight_layout()  # Fixes layout so dates don't get cut off
    
    # 4. Show the plot
    print("Opening Bar Chart...")
    plt.show()

# --- Test Block ---
if __name__ == "__main__":
    # This allows you to test the graphs without running the full main menu
    print("1. Testing Pie Chart...")
    plot_category_pie_chart()
    
    print("2. Testing Trend Chart...")
    plot_spending_trend()