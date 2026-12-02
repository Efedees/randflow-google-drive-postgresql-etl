import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from extract.extract_data import extract_csv
from transform.transform_data import (
    remove_duplicates,
    clean_customers,
    clean_transactions,
    standardise_text,
    standardise_customers,
    standardise_status,
    clean_transaction_dates,
    calculate_signed_amount,
    clean_other_dates,
    add_audit_fields,
    rename_columns
)
from load.load_data import load_data


def run_pipeline():
    print("\nStarting RandFlow ETL Pipeline...")

    # 1. Extract
    customers = extract_csv("customers.csv")
    accounts = extract_csv("accounts.csv")
    transactions = extract_csv("transactions.csv")

    # 2. Remove duplicates
    customers = remove_duplicates(customers, "customers.csv")
    accounts = remove_duplicates(accounts, "accounts.csv")
    transactions = remove_duplicates(transactions, "transactions.csv")

    # 3. Clean missing values
    customers = clean_customers(customers)
    transactions = clean_transactions(transactions)

    # 4. Standardise text
    customers = standardise_text(customers)
    accounts = standardise_text(accounts)
    transactions = standardise_text(transactions)

    customers = standardise_customers(customers)
    accounts = standardise_status(accounts, "Account Status")
    transactions = standardise_status(transactions, "Status")

    # 5. Transform dates and amounts
    transactions = clean_transaction_dates(transactions)
    transactions = calculate_signed_amount(transactions)

    customers, accounts = clean_other_dates(customers, accounts)

    # 6. Add audit fields
    customers, accounts, transactions = add_audit_fields(
        customers, accounts, transactions
    )

    # 7. Rename columns
    customers, accounts, transactions = rename_columns(
        customers, accounts, transactions
    )

    # 8. Load into PostgreSQL
    load_data(customers, accounts, transactions)

    print("\nRandFlow ETL Pipeline completed!")


if __name__ == "__main__":
    run_pipeline()