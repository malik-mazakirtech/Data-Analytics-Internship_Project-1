import pandas as pd

df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("=== Missing Values ===")
print(df.isnull().sum())

print("\n=== Duplicate Rows ===")
print(df.duplicated().sum())

# Handle missing values
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Remove duplicates
df = df.drop_duplicates()

# Verify dates
df["Date"] = pd.to_datetime(df["Date"])

# Save cleaned file
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned file saved as Cleaned_Dataset.xlsx")