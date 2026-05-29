import pandas as pd


# -----------------------------
# LOAD DATA
# -----------------------------
def load_data():
    df = pd.read_csv('sales_data.csv')
    return df


# -----------------------------
# CLEAN DATA
# -----------------------------
def clean_data(df):

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Fill missing values if any
    df.fillna(0, inplace=True)

    return df


# -----------------------------
# ANALYZE DATA
# -----------------------------
def analyze_data(df):

    # Total revenue
    total_revenue = df['Total_Sales'].sum()

    # Best-selling product
    best_product = (
        df.groupby('Product')['Quantity']
        .sum()
        .idxmax()
    )

    # Highest revenue product
    highest_revenue_product = (
        df.groupby('Product')['Total_Sales']
        .sum()
        .idxmax()
    )

    # Average sales
    average_sales = df['Total_Sales'].mean()

    return {
        'total_revenue': total_revenue,
        'best_product': best_product,
        'highest_revenue_product': highest_revenue_product,
        'average_sales': average_sales
    }


# -----------------------------
# GENERATE REPORT
# -----------------------------
def generate_report(results):

    print("\n========== SALES REPORT ==========")

    print(f"\nTotal Revenue: ₹{results['total_revenue']:,.2f}")

    print(f"\nBest Selling Product: {results['best_product']}")

    print(
        f"\nHighest Revenue Product: "
        f"{results['highest_revenue_product']}"
    )

    print(
        f"\nAverage Sale Value: "
        f"₹{results['average_sales']:,.2f}"
    )

    print("\n==================================")


# -----------------------------
# MAIN FUNCTION
# -----------------------------
def main():

    # Load data
    df = load_data()

    # Clean data
    df = clean_data(df)

    # Analyze data
    results = analyze_data(df)

    # Generate report
    generate_report(results)


if __name__ == "__main__":
    main()