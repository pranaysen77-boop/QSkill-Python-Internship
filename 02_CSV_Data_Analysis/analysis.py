import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Load dataset
df = pd.read_csv("sales_data.csv")

print("=" * 45)
print("      BASIC DATA ANALYSIS (PANDAS)")
print("=" * 45)
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Summary:")
print(df.describe())

# Required basic analysis: averages & totals
avg_revenue = df["Revenue"].mean()
avg_profit = df["Profit"].mean()
avg_rating = df["Customer_Rating"].mean()
total_revenue = df["Revenue"].sum()

print(f"\nAverage Revenue: ₹{avg_revenue:,.2f}")
print(f"Average Profit:  ₹{avg_profit:,.2f}")
print(f"Average Rating:  {avg_rating:.2f} / 5")
print(f"Total Revenue:   ₹{total_revenue:,.2f}")

# Category-wise summary
print("\nCategory-wise Total Revenue & Profit:")
print(df.groupby("Category")[["Units_Sold", "Revenue", "Profit"]].sum())

# 2. Visualizations
sns.set_theme(style="whitegrid")

# Bar Chart: Total Revenue by Category
plt.figure(figsize=(8, 5))
category_rev = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
sns.barplot(x=category_rev.index, y=category_rev.values, palette="viridis")
plt.title("Total Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("bar_chart_revenue.png")
plt.show()

# Scatter Plot: Ad Spend vs Revenue
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Ad_Spend",
    y="Revenue",
    hue="Category",
    size="Profit",
    sizes=(80, 300),
)
plt.title("Ad Spend vs Revenue (by Category)")
plt.xlabel("Ad Spend (₹)")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("scatter_ad_vs_revenue.png")
plt.show()

# Heatmap: Correlation between numeric columns
plt.figure(figsize=(8, 6))
numeric_cols = df.select_dtypes(include="number")
corr = numeric_cols.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap of Sales Metrics")
plt.tight_layout()
plt.savefig("heatmap_correlation.png")
plt.show()

print("\nDone! 3 chart images folder mein save ho gayi hain:")
print("1. bar_chart_revenue.png")
print("2. scatter_ad_vs_revenue.png")
print("3. heatmap_correlation.png")