import pandas as pd

records = [
    {"Store": "Northgate", "Category": "Electronics", "Units": 12, "Unit_Price": 50.0, "Discount": 0.10},
    {"Store": "Northgate", "Category": "Home",        "Units": 20, "Unit_Price": 25.0, "Discount": 0.05},
    {"Store": "Harbor",    "Category": "Electronics", "Units": 18, "Unit_Price": 50.0, "Discount": 0.15},
    {"Store": "Harbor",    "Category": "Home",        "Units": 10, "Unit_Price": 25.0, "Discount": 0.00},
    {"Store": "Summit",    "Category": "Electronics", "Units": 25, "Unit_Price": 50.0, "Discount": 0.20},
    {"Store": "Summit",    "Category": "Home",        "Units": 15, "Unit_Price": 25.0, "Discount": 0.10},
]

df = pd.DataFrame(records)

df["Revenue"] = df["Units"] * df["Unit_Price"]
df["Net_Revenue"] = df["Revenue"] * (1 - df["Discount"])

high_net = df[df["Net_Revenue"] >= 600]

sorted_df = df.sort_values(by="Net_Revenue", ascending=False)

grouped_df = df.groupby("Store", as_index=False).agg(
    Total_Units=("Units", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Net_Revenue=("Net_Revenue", "sum"),
    Avg_Net_Revenue=("Net_Revenue", "mean")
)

category_counts = df["Category"].value_counts()
df["Performance_Tier"] = df["Net_Revenue"].apply(
    lambda x: "High" if x >= 700 else ("Medium" if x >= 400 else "Low")
)

best_store_idx = grouped_df["Total_Net_Revenue"].idxmax()
best_store = grouped_df.loc[best_store_idx, "Store"]
best_store_revenue = grouped_df.loc[best_store_idx, "Total_Net_Revenue"]

print(df)
print("\nFiltered (Net_Revenue >= 600):")
print(high_net)
print("\nSorted by Net_Revenue:")
print(sorted_df)
print("\nGrouped by Store:")
print(grouped_df)
print("\nCategory value_counts:")
print(category_counts)
print(f"\nBest store: {best_store} (${best_store_revenue:.2f})")