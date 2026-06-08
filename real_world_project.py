import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("retail_sales_dataset.csv")

# Dataset information
print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

print("\nSummary Statistics:")
print(df.describe())

# Sales by Product Category
sales = df.groupby("Product Category")["Total Amount"].sum()

plt.figure(figsize=(8,5))
sales.plot(kind="bar")
plt.title("Total Sales by Product Category")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# Gender Distribution
gender = df["Gender"].value_counts()

plt.figure(figsize=(6,6))
gender.plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("gender_distribution.png")
plt.show()

# Age Distribution
plt.figure(figsize=(8,5))
plt.hist(df["Age"], bins=10)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("age_distribution.png")
plt.show()