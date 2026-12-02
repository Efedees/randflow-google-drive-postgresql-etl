# RandFlow – Financial Data ETL Pipeline

## Project Overview

RandFlow is a Python-based ETL (Extract, Transform, Load) pipeline developed for a fictional digital bank, Sablewave Financial.

The project processes customer, account and transaction CSV files, applies data quality transformations, and loads the cleaned data into a PostgreSQL database for validation and business analysis.

## Objectives

- Extract financial data from CSV files downloaded from Google Drive.
- Clean and standardise raw datasets using Python and pandas.
- Handle duplicate records and missing values.
- Calculate signed transaction amounts.
- Load processed data into PostgreSQL staging tables.
- Validate data quality and perform SQL-based business analysis.

## Technology Stack

- Python 3
- pandas
- PostgreSQL 18
- SQLAlchemy
- psycopg2
- python-dotenv
- VS Code
- pgAdmin

## Project Structure

```text
RandFlow/
├── config/
├── data/
├── extract/
├── transform/
├── load/
├── sql/
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## ETL Process

### 1. Extract
Reads the customer, account and transaction CSV files into pandas DataFrames.

### 2. Transform
- Removes exact duplicate records.
- Standardises text formatting.
- Converts email addresses to lowercase.
- Handles missing values.
- Removes transactions with missing amounts or invalid transaction dates.
- Calculates signed transaction amounts.
- Adds source-file audit information.

### 3. Load
Loads the transformed datasets into the PostgreSQL `staging` schema.

The current implementation uses a full refresh: existing staging records are cleared and the three datasets are reloaded together within a database transaction.

## Data Validation Results

| Dataset | Records loaded |
|---|---:|
| Customers | 150 |
| Accounts | 220 |
| Transactions | 1,930 |

Additional validation confirmed:
- 7 customer records retained with missing emails.
- 11 account records retained with missing opening balances.
- No missing transaction amounts in the loaded dataset.
- No missing transaction load timestamps.

## Business Analysis

SQL joins were used to analyse completed transactions by customer segment.

The analysis identified:
- Business: highest transaction count (550).
- Student: highest net transaction value (363,902.05).

## Implementation Scope and Limitations

The CSV files were downloaded from Google Drive and extracted locally. Automated Google Drive API integration was not implemented.

The current pipeline performs a full refresh rather than incremental or individual-file loading.

## Running the Project

1. Install Python and PostgreSQL.
2. Create a PostgreSQL database and the required staging tables.
3. Create a `.env` file containing your database connection settings.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the pipeline from the project root:

```bash
python main.py
```

## Security

Database credentials are stored in environment variables and excluded from version control using `.gitignore`.

Original source CSV files are also excluded from the public repository.

## Project Status

Core ETL implementation, PostgreSQL loading, SQL validation and business analysis completed.