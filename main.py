"""
Sales Data Analysis Using Python
Combines CSV files, cleans data, analyzes sales, and creates charts.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_and_combine_data():
    """Load and combine every CSV file found in the data folder."""
    csv_files = sorted(DATA_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {DATA_DIR}. Add sales CSV files to the data folder."
        )

    frames = [pd.read_csv(file) for file in csv_files]
    data = pd.concat(frames, ignore_index=True)
    print(f"Loaded {len(csv_files)} CSV file(s).")
    return data


def clean_data(data):
    """Clean dates, text fields, and missing numeric/text values."""
    data = data.copy()
    data.columns = data.columns.str.strip()

    required_columns = ["Date", "Product", "Quantity", "UnitPrice", "City"]
    missing_columns = [col for col in required_columns if col not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")

    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data = data.dropna(subset=["Date"])

    for column in ["Product", "City"]:
        data[column] = data[column].fillna("").astype(str).str.strip()
        data[column] = data[column].replace("", "Unknown")

    for column in ["Quantity", "UnitPrice"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
        median_value = data[column].median()
        data[column] = data[column].fillna(median_value if pd.notna(median_value) else 0)

    if "Category" in data.columns:
        data["Category"] = data["Category"].fillna("Unknown").astype(str).str.strip()
        data["Category"] = data["Category"].replace("", "Unknown")

    data["Sales"] = data["Quantity"] * data["UnitPrice"]
    return data


def analyze_sales(data):
    """Print key business insights and return grouped summaries."""
    data = data.copy()
    data["Month"] = data["Date"].dt.to_period("M").astype(str)

    monthly_sales = data.groupby("Month")["Sales"].sum().sort_index()
    product_sales = data.groupby("Product")["Sales"].sum().sort_values(ascending=False)
    city_sales = data.groupby("City")["Sales"].sum().sort_values(ascending=False)

    print("\n========== SALES ANALYSIS REPORT ==========")
    print(f"Total orders       : {len(data)}")
    print(f"Total sales        : Rs. {data['Sales'].sum():,.2f}")
    print(f"Average order sale : Rs. {data['Sales'].mean():,.2f}")
    print("\nMonthly Sales:")
    print(monthly_sales.to_string())
    print("\nTop 5 Products:")
    print(product_sales.head(5).to_string())
    print("\nSales by City:")
    print(city_sales.to_string())
    print("===========================================\n")

    return monthly_sales, product_sales, city_sales


def create_charts(monthly_sales, product_sales, city_sales):
    """Save charts for monthly sales, top products, and sales by city."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    plt.figure(figsize=(9, 5))
    monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales (Rs.)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales.png")
    plt.close()

    plt.figure(figsize=(9, 5))
    product_sales.head(5).sort_values().plot(kind="barh", title="Top 5 Products by Sales")
    plt.xlabel("Sales (Rs.)")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_products.png")
    plt.close()

    plt.figure(figsize=(9, 5))
    city_sales.sort_values(ascending=False).plot(kind="bar", title="Sales by City")
    plt.xlabel("City")
    plt.ylabel("Sales (Rs.)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "city_sales.png")
    plt.close()

    print(f"Charts saved in: {OUTPUT_DIR}")


def main():
    print("SALES DATA ANALYSIS USING PYTHON")
    raw_data = load_and_combine_data()
    print(f"Rows before cleaning: {len(raw_data)}")
    cleaned_data = clean_data(raw_data)
    print(f"Rows after cleaning : {len(cleaned_data)}")

    cleaned_data.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
    monthly, products, cities = analyze_sales(cleaned_data)
    create_charts(monthly, products, cities)
    print("Analysis completed successfully!")


if __name__ == "__main__":
    main()
