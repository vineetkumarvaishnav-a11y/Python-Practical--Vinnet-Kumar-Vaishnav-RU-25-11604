# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 5
# Question: 5.1

import pandas as pd
from pathlib import Path

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Furniture", "Chair", 2, 2500],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 4, 900],
    [1004, "2026-01-05", "West", "Stationery", "Notebook", 10, 60],
    [1005, "2026-01-06", "North", "Furniture", "Desk", 1, 6500],
    [1006, "2026-01-07", "South", "Electronics", "Monitor", 2, 8500],
    [1007, "2026-01-08", "East", "Stationery", "Pen", 20, 15],
    [1008, "2026-01-09", "West", "Electronics", "Mouse", None, 500],
    [1009, "2026-01-10", "North", "Furniture", "Chair", 3, None],
    [1010, "2026-01-11", "South", "Stationery", "Notebook", 8, 60],
    [1011, "2026-01-12", "East", "Electronics", "Keyboard", 2, 900],
    [1012, "2026-01-13", "West", "Furniture", "Desk", 1, 6500],
    [1013, "2026-01-14", "North", "Electronics", "Monitor", 1, 8500],
    [1014, "2026-01-15", "South", "Stationery", "Pen", 15, 15],
    [1015, "2026-01-16", "East", "Furniture", "Chair", 2, 2500],
    [1011, "2026-01-12", "East", "Electronics", "Keyboard", 2, 900],
    [1014, "2026-01-15", "South", "Stationery", "Pen", 15, 15]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]

def main():
    df = pd.DataFrame(data, columns=columns)
    print("--- RAW DATA ---")
    print(df.to_string(index=False))
    print("\nMissing values before cleaning:\n", df.isna().sum())
    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    # Series arithmetic creates Total_Sales from aligned row indexes.
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    print("\n--- CLEANED DATA (loc) ---")
    print(df.loc[:, ["Order_ID", "Region", "Product", "Total_Sales"]].to_string(index=False))
    print("\n--- FIRST FIVE ROWS (iloc) ---")
    print(df.iloc[:5].to_string(index=False))
    print("\n--- REGION SUMMARY ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- CATEGORY SUMMARY ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df.describe(include="all").to_string())
    output = Path(__file__).resolve().parent / "cleaned_sales.csv"
    df.to_csv(output, index=False)
    print(f"\nCleaned data saved to {output.name}")

if __name__ == "__main__":
    main()
