import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns


# Get correct file path
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "sales_data.csv")

# Read CSV
df = pd.read_csv(csv_path)

# ---- SALES ANALYSIS ----
total_sales = df["Sales"].sum()
sales_by_product = df.groupby("Product")["Sales"].sum()
sales_by_region = df.groupby("Region")["Sales"].sum()

print("Total Sales:", total_sales)
print("\nSales by Product:")
print(sales_by_product)
print("\nSales by Region:")
print(sales_by_region)

# ---- VISUALIZATION ----

# Bar chart: Sales by Product
plt.figure()
sales_by_product.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# Bar chart: Sales by Region
plt.figure()
sales_by_region.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# ---- SEABORN VISUALIZATION ----
plt.figure()
sns.barplot(x=sales_by_product.index, y=sales_by_product.values)
plt.title("Sales Distribution by Product (Seaborn)")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()
