
# ISM2411 Lab 15 — Aggregate & Chart
# Name: Hayden Gunter

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD THE DATA
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print("DATA PREVIEW:")
print(df.head())
print(df.info())


# QUESTION 1: TOTAL REVENUE BY REGION

revenue_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

print("\nQUESTION 1: Total Revenue by Region")
print(revenue_by_region)

# Bar chart showing total revenue by region
plt.figure(figsize=(8, 5))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

print(
    f"The {revenue_by_region.iloc[0]['region']} region "
    f"generated the highest revenue at "
    f"${revenue_by_region.iloc[0]['revenue']:,.2f}."
)


# QUESTION 2: MONTHLY REVENUE TREND

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

monthly_revenue.columns = ["month", "revenue"]

print("\nQUESTION 2: Monthly Revenue")
print(monthly_revenue)

# Line chart showing monthly revenue
plt.figure(figsize=(9, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

average_monthly_revenue = monthly_revenue["revenue"].mean()
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
percentage_above_average = (
    (peak_month["revenue"] - average_monthly_revenue)
    / average_monthly_revenue
) * 100

print(
    f"Month {int(peak_month['month'])} had the highest revenue, "
    f"which was {percentage_above_average:.2f}% above the "
    f"average monthly revenue."
)


# QUESTION 3: ORDER REVENUE DISTRIBUTION

print("\nQUESTION 3: Revenue Statistics")
print("Mean revenue:", df["revenue"].mean())
print("Median revenue:", df["revenue"].median())
print("Revenue skewness:", df["revenue"].skew())

# Histogram showing the distribution of order revenue
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, edgecolor="black")
plt.title("Distribution of Order Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

if df["revenue"].skew() > 0:
    print(
        "Revenue is right-skewed. The mean can be higher than "
        "the median because of unusually large orders."
    )
elif df["revenue"].skew() < 0:
    print(
        "Revenue is left-skewed. Lower-value transactions can "
        "pull the mean below the median."
    )
else:
    print("Revenue is approximately symmetric.")


# QUESTION 4: CUSTOM BUSINESS CHART

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=True)
)

print("\nQUESTION 4: Revenue by Product Category")
print(category_revenue)

# Horizontal bar chart makes it easy to compare categories
plt.figure(figsize=(9, 6))
plt.barh(category_revenue.index, category_revenue.values)
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# I chose a horizontal bar chart because it makes it easier to
# compare revenue across product categories and read category names.


# QUESTION 5: SEABORN VERSION OF QUESTION 1

plt.figure(figsize=(8, 5))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue"
)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q5_seaborn.png")
plt.show()

# Seaborn creates a similar bar chart with a simpler plotting
# command and built-in statistical plotting features.


# QUESTION 6: AGGREGATION WITH .AGG()

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "nunique")
    )
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nQUESTION 6: Regional Summary")
print(region_summary)

most_orders_region = region_summary["order_count"].idxmax()
highest_aov_region = region_summary["average_order_value"].idxmax()

print("Region with the most orders:", most_orders_region)
print("Region with the highest average order value:", highest_aov_region)


# QUESTION 7: CHART ORGANIZATION
# Each chart above has its own section comment, title, axis labels,
# and saved PNG file in the charts folder.


# REFLECTION

# 1. Grouping and aggregating data makes it easier to identify
#    patterns and compare sales across regions and months.

# 2. Visualizations make the results easier to understand because
#    charts show trends and differences more clearly than raw data.

# 3. I learned how to use pandas groupby and agg, Matplotlib,
#    and Seaborn to analyze and visualize sales data.

print("\nLAB 15 COMPLETE!")
