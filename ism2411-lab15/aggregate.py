import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Q1: Revenue by Region

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

print(region_revenue)
# The South region generated the highest total revenue at $605,454.95.

# Q2: Monthly Revenue Trend

df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"],
         marker="o", color="steelblue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

average = monthly_revenue["revenue"].mean()
peak = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
percentage = (peak["revenue"] - average) / average * 100

print("Peak month:", int(peak["month"]))
print("Peak revenue:", round(peak["revenue"], 2))
print("Average monthly revenue:", round(average, 2))
print("Percentage above average:", round(percentage, 2))
# December had the highest revenue at $199,684.11, which was 26.48% above the monthly average.

# Q3: Order Size Distribution

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20, color="steelblue", edgecolor="black")

# Seaborn allows me to pass the DataFrame and column name directly,
# while Matplotlib requires me to pass the column itself.
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median order size:", round(df["revenue"].median(), 2))
print("Mean order size:", round(df["revenue"].mean(), 2))
# The distribution is right-skewed, so the median of $144.99 is a better measure of a typical order than the mean of $409.32, which is affected by large orders.

# Q4: Average Order Value by Region
# Which region has the highest average order value?
# A bar chart makes it easy to compare average order values across regions.

region_average = df.groupby("region")["revenue"].mean().reset_index()
region_average = region_average.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_average["region"], region_average["revenue"], color="seagreen")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print(region_average)
# The North region had the highest average order value at $454.00.

# Exercise 6: Multiple Aggregations

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary)
# The South region had the most orders with 1,465.
# The North region had the highest average order value at $454.00.

# Self-Assessment

# 1. All four charts have clear titles and axis labels that make the main findings easy to understand. Using month names instead of numbers could make the monthly revenue chart clearer.

# 2. The South generated $605,454.95 in revenue, which was 28.61% above the average regional revenue. December generated $199,684.11 in revenue, which was 26.48% above the monthly average.
# The mean order size was $409.32 compared to a median of $144.99, showing that large orders increased the mean.

# 3. The most difficult part was choosing the appropriate chart type and interpreting the results. This lab helped me become more comfortable with grouping data and creating visualizations.