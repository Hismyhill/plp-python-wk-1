# PLP Python Assignment: Week 7 - Data Analysis and Visualization
# Author: Ismaeel

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# --- Setup: Create a sample dataset and save it to CSV ---
# This part is just to ensure the script is runnable and has a data file to work with.
try:
    data = {
        'Date': pd.to_datetime([
            '2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05',
            '2023-01-06', '2023-01-07', '2023-01-08', '2023-01-09', '2023-01-10'
        ]),
        'Region': ['North', 'South', 'North', 'East', 'West', 'South', 'West', 'North', 'East', 'South'],
        'Product': ['Laptop', 'Mouse', 'Laptop', 'Keyboard', 'Monitor', 'Mouse', 'Monitor', 'Laptop', 'Keyboard', 'Mouse'],
        'Units Sold': [10, 150, 12, 80, 20, 140, 22, 15, 75, 160],
        'Revenue': [12000, 3750, 14400, 4000, 7000, 3500, 7700, 18000, 3750, np.nan] # Intentionally add a missing value
    }
    df_initial = pd.DataFrame(data)
    df_initial.to_csv('sales_data.csv', index=False)
    print("--- Setup: 'sales_data.csv' created successfully. ---\n")
except Exception as e:
    print(f"Setup failed: Could not create the initial CSV file. Error: {e}")


# --- Task 1: Load and Explore the Dataset ---
print("--- Task 1: Loading and Exploring Data ---")

try:
    # Load the dataset from the CSV file
    file_path = 'sales_data.csv'
    df = pd.read_csv(file_path)

    # Display the first few rows
    print("\n1. First 5 rows of the dataset (.head()):")
    print(df.head())

    # Explore the structure (data types, non-null counts)
    print("\n2. Dataset structure and info (.info()):")
    df.info()

    # Check for missing values
    print("\n3. Checking for missing values (.isnull().sum()):")
    print(df.isnull().sum())

    # Clean the dataset: Fill missing 'Revenue' with the mean of the column
    mean_revenue = df['Revenue'].mean()
    df['Revenue'].fillna(mean_revenue, inplace=True)
    print(f"\n4. Cleaned Data: Missing 'Revenue' filled with the mean value ({mean_revenue:.2f}).")
    print("Verifying no more missing values:")
    print(df.isnull().sum())

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found. Please ensure it is in the correct directory.")
except Exception as e:
    print(f"An error occurred: {e}")


# --- Task 2: Basic Data Analysis ---
print("\n\n--- Task 2: Basic Data Analysis ---")

# Compute basic statistics for numerical columns
print("\n1. Basic statistics of numerical columns (.describe()):")
print(df.describe())

# Perform grouping on a categorical column ('Product') and compute the mean of numerical columns
print("\n2. Grouping by 'Product' and calculating mean 'Units Sold' and 'Revenue':")
product_analysis = df.groupby('Product')[['Units Sold', 'Revenue']].mean()
print(product_analysis)

# Identify patterns or findings
print("\n3. Findings from Analysis:")
print("- The 'Laptop' is the highest revenue-generating product on average, despite 'Mouse' having the highest average units sold.")
print("- This suggests 'Laptop' has a much higher price point than other products.")


# --- Task 3: Data Visualization ---
print("\n\n--- Task 3: Data Visualization ---")
print("Generating and displaying 4 plots...")

# Set a nice style for the plots
sns.set_style("whitegrid")

# Ensure the 'Date' column is in datetime format for plotting
df['Date'] = pd.to_datetime(df['Date'])

# 1. Line Chart: Revenue trend over time
plt.figure(figsize=(10, 6))
daily_revenue = df.groupby('Date')['Revenue'].sum()
plt.plot(daily_revenue.index, daily_revenue.values, marker='o', linestyle='-')
plt.title('Daily Revenue Trend')
plt.xlabel('Date')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Bar Chart: Total revenue per product
plt.figure(figsize=(10, 6))
total_revenue_by_product = df.groupby('Product')['Revenue'].sum().sort_values()
total_revenue_by_product.plot(kind='bar', color=sns.color_palette('viridis'))
plt.title('Total Revenue by Product')
plt.xlabel('Product')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 3. Histogram: Distribution of Units Sold
plt.figure(figsize=(10, 6))
plt.hist(df['Units Sold'], bins=10, color='skyblue', edgecolor='black')
plt.title('Distribution of Units Sold per Transaction')
plt.xlabel('Number of Units Sold')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# 4. Scatter Plot: Relationship between Units Sold and Revenue
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Units Sold', y='Revenue', hue='Product', s=100)
plt.title('Relationship between Units Sold and Revenue')
plt.xlabel('Units Sold')
plt.ylabel('Revenue ($)')
plt.legend(title='Product')
plt.tight_layout()
plt.show()

print("\n--- All tasks completed. ---")