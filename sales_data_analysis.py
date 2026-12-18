# ==========================================
# SALES DATA ANALYSIS PROJECT
# Created by: Monisha G
# Technologies: Python, Pandas, Matplotlib
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

# 1. Sample Sales Dataset
data = {
    "Product": [
        "Laptop", "Mobile", "Tablet", "Laptop", "Mobile",
        "Headphones", "Tablet", "Laptop", "Mobile", "Headphones"
    ],
    "Category": [
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Electronics", "Accessories",
        "Electronics", "Electronics", "Electronics", "Accessories"
    ],
    "Quantity": [5, 10, 8, 3, 12, 15, 6, 4, 9, 20],
    "Price": [50000, 20000, 15000, 50000, 20000,
              2000, 15000, 50000, 20000, 2000]
}

# 2. Create DataFrame
df = pd.DataFrame(data)

# 3. Calculate Total Sales
df["Total Sales"] = df["Quantity"] * df["Price"]

print("\n========== SALES DATASET ==========")
print(df.to_string(index=False))

# 4. Overall Sales Analysis
total_revenue = df["Total Sales"].sum()
total_quantity = df["Quantity"].sum()
average_sales = df["Total Sales"].mean()

best_product = df.groupby("Product")["Quantity"].sum().idxmax()
highest_revenue_product = df.groupby("Product")["Total Sales"].sum().idxmax()

print("\n========== SALES ANALYSIS ==========")
print("Total Revenue: Rs.", total_revenue)
print("Total Quantity Sold:", total_quantity)
print("Average Sales: Rs.", round(average_sales, 2))
print("Best Selling Product:", best_product)
print("Highest Revenue Product:", highest_revenue_product)

# 5. Product-wise Sales
product_sales = df.groupby("Product")["Total Sales"].sum()

print("\n========== PRODUCT WISE SALES ==========")
print(product_sales)

# 6. Category-wise Sales
category_sales = df.groupby("Category")["Total Sales"].sum()

print("\n========== CATEGORY WISE SALES ==========")
print(category_sales)

# 7. Sales Performance
print("\n========== SALES PERFORMANCE ==========")

if total_revenue >= 1000000:
    print("Sales Performance: Excellent")
elif total_revenue >= 500000:
    print("Sales Performance: Good")
else:
    print("Sales Performance: Needs Improvement")

# 8. Save Results as CSV
df.to_csv("sales_analysis_results.csv", index=False)
print("\nSales report saved successfully!")

# 9. Bar Chart - Product-wise Revenue
plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar")

plt.title("Product Wise Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Total Sales (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("product_sales_chart.png")
plt.show()

# 10. Pie Chart - Quantity Distribution
plt.figure(figsize=(8, 8))

df.groupby("Product")["Quantity"].sum().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Product Quantity Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("quantity_distribution.png")
plt.show()

print("\n========== PROJECT COMPLETED SUCCESSFULLY ==========")