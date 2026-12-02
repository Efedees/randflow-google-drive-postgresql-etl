import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from config.config import engine


def load_data(customers, accounts, transactions):
    try:
        with engine.begin() as connection:

            # Clear existing records in child-to-parent order
            connection.exec_driver_sql(
                "DELETE FROM staging.transactions"
            )
            connection.exec_driver_sql(
                "DELETE FROM staging.accounts"
            )
            connection.exec_driver_sql(
                "DELETE FROM staging.customers"
            )

            # Load records in parent-to-child order
            customers.to_sql(
                "customers",
                connection,
                schema="staging",
                if_exists="append",
                index=False
            )

            accounts.to_sql(
                "accounts",
                connection,
                schema="staging",
                if_exists="append",
                index=False
            )

            transactions.to_sql(
                "transactions",
                connection,
                schema="staging",
                if_exists="append",
                index=False
            )

        print("Data loaded successfully!")

    except Exception as error:
        print("Data loading failed:", error)
        raise