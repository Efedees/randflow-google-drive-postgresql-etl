import pandas as pd
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from extract.extract_data import extract_csv


def inspect_data(df, filename):
    print(f"\n--- Data quality report: {filename} ---")

    # Check column data types
    print("\nColumn data types:")
    print(df.dtypes)

    # Check missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Check duplicate rows
    print("\nDuplicate rows:", df.duplicated().sum())

def inspect_missing_amounts(df):
    print("\n--- Transactions with missing amounts ---")
    print(df[df["Amount"].isnull()].head(10))


def remove_duplicates(df, filename):
    original_count = len(df)

    df = df.drop_duplicates()

    removed = original_count - len(df)

    print(f"{filename}: Removed {removed} duplicate rows")

    return df

def clean_customers(df):
    # Replace missing email addresses with None
    df["Email Address"] = df["Email Address"].where(
        df["Email Address"].notna(), None
    )

    # Store phone numbers as text
    df["Phone Number"] = df["Phone Number"].astype("string")

    return df

def clean_transactions(df):
    original_count = len(df)

    # Remove transactions without an amount
    df = df.dropna(subset=["Amount"])

    removed = original_count - len(df)

    print(f"Transactions without amounts removed: {removed}")

    return df

def standardise_text(df):
    for column in df.select_dtypes(include=["object", "str"]).columns:
        df[column] = df[column].str.strip()

    return df

def standardise_customers(df):
    # Convert names and cities to title case
    df["Full Name"] = df["Full Name"].str.title()
    df["City"] = df["City"].str.title()

    # Convert email addresses to lowercase
    df["Email Address"] = df["Email Address"].str.lower()

    # Standardise customer segments
    df["Customer Segment"] = df["Customer Segment"].str.title()

    return df

def standardise_status(df, column):
    df[column] = df[column].str.title()
    return df

def clean_transaction_dates(df):
    # Convert transaction dates into proper date values
    df["Transaction Date"] = pd.to_datetime(
        df["Transaction Date"], errors="coerce"
    )

    original_count = len(df)

    # Remove transactions with missing or invalid dates
    df = df.dropna(subset=["Transaction Date"])

    removed = original_count - len(df)

    print(f"Transactions with invalid dates removed: {removed}")

    return df

def calculate_signed_amount(df):
    money_in = ["Deposit", "Refund"]

    # Correct negative deposits and refunds
    df.loc[df["Transaction Type"].isin(money_in), "Amount"] = (
        df.loc[df["Transaction Type"].isin(money_in), "Amount"].abs()
    )

    # Make money-out transactions negative
    df.loc[~df["Transaction Type"].isin(money_in), "Amount"] = (
        -df.loc[~df["Transaction Type"].isin(money_in), "Amount"].abs()
    )

    # Create the signed_amount column
    df["signed_amount"] = df["Amount"]

    return df

def clean_other_dates(customers, accounts):
    customers["Join Date"] = pd.to_datetime(
        customers["Join Date"], errors="coerce"
    )

    accounts["Open Date"] = pd.to_datetime(
        accounts["Open Date"], errors="coerce"
    )

    return customers, accounts

def add_audit_fields(customers, accounts, transactions):
    customers["source_file"] = "customers.csv"
    accounts["source_file"] = "accounts.csv"
    transactions["source_file"] = "transactions.csv"

    return customers, accounts, transactions

def rename_columns(customers, accounts, transactions):
    customers.columns = [
        "customer_id", "full_name", "email_address",
        "phone_number", "city", "join_date",
        "customer_segment", "source_file"
    ]

    accounts.columns = [
        "account_id", "customer_id", "account_type",
        "currency", "opening_balance", "open_date",
        "account_status", "source_file"
    ]

    transactions.columns = [
        "transaction_id", "account_id", "transaction_date",
        "transaction_type", "description", "category",
        "amount", "currency", "channel", "status",
        "signed_amount", "source_file"
    ]

    return customers, accounts, transactions

if __name__ == "__main__":
    customers = extract_csv("customers.csv")
    accounts = extract_csv("accounts.csv")
    transactions = extract_csv("transactions.csv")

    # Remove exact duplicates
    customers = remove_duplicates(customers, "customers.csv")
    accounts = remove_duplicates(accounts, "accounts.csv")
    transactions = remove_duplicates(transactions, "transactions.csv")

    # Clean missing values
    customers = clean_customers(customers)
    transactions = clean_transactions(transactions)

    # Standardise text
    customers = standardise_text(customers)
    accounts = standardise_text(accounts)
    transactions = standardise_text(transactions)

    customers = standardise_customers(customers)
    accounts = standardise_status(accounts, "Account Status")
    transactions = standardise_status(transactions, "Status")

    # Clean dates and calculate signed amounts
    transactions = clean_transaction_dates(transactions)
    transactions = calculate_signed_amount(transactions)

    customers, accounts = clean_other_dates(customers, accounts)

    # Add audit information
    customers, accounts, transactions = add_audit_fields(
        customers, accounts, transactions
    )

    # Rename columns for PostgreSQL
    customers, accounts, transactions = rename_columns(
        customers, accounts, transactions
    )

    # Inspect transformed data
    inspect_data(customers, "customers.csv")
    inspect_data(accounts, "accounts.csv")
    inspect_data(transactions, "transactions.csv")

    # Verify transaction amounts
    print("\nTransaction amount verification:")
    print(transactions[["transaction_type", "amount", "signed_amount"]].head(10))

    # Verify PostgreSQL column names
    print("\nCustomers columns:")
    print(customers.columns.tolist())

    print("\nAccounts columns:")
    print(accounts.columns.tolist())

    print("\nTransactions columns:")
    print(transactions.columns.tolist())