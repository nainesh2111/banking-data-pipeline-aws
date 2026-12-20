
import pandas as pd

# EXTRACT
df = pd.read_csv("../data/banking_transactions_raw.csv")

print("Raw data loaded:", len(df))

# TRANSFORM

# Convert date column into datetime
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

# Standardize text columns
df["transaction_type"] = (
    df["transaction_type"].str.strip().str.upper()
)

df["transaction_status"] = (
    df["transaction_status"].str.strip().str.upper()
)

# Create additional columns
df["transaction_month"] = (
    df["transaction_date"].dt.month
)

df["transaction_year"] = (
    df["transaction_date"].dt.year
)

# Validate transaction amounts
df = df[df["amount"] > 0]

# LOAD
df.to_csv(
    "../data/banking_transactions_processed.csv",
    index=False
)

print("ETL completed successfully!")
print("Processed records:", len(df))
print(df.head())
