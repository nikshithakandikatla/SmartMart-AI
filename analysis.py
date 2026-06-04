import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("dataset/SuperMarket Analysis.csv")

# 1. Sales by Product Line
sales = df.groupby('Product line')['Sales'].sum()

plt.figure(figsize=(10,5))
sales.plot(kind='bar')
plt.title("Sales by Product Line")
plt.tight_layout()
plt.savefig("screenshots/product_line_sales.png")
plt.close()

# 2. Sales by Branch
branch = df.groupby('Branch')['Sales'].sum()

plt.figure(figsize=(6,4))
branch.plot(kind='bar')
plt.title("Sales by Branch")
plt.tight_layout()
plt.savefig("screenshots/branch_sales.png")
plt.close()

# 3. Payment Method Distribution
payment = df['Payment'].value_counts()

plt.figure(figsize=(6,6))
payment.plot(kind='pie', autopct='%1.1f%%')
plt.title("Payment Methods")
plt.ylabel("")
plt.savefig("screenshots/payment_methods.png")
plt.close()

# 4. Customer Ratings
plt.figure(figsize=(8,5))
df['Rating'].hist(bins=10)
plt.title("Customer Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.savefig("screenshots/customer_ratings.png")
plt.close()

print("All charts generated successfully!")