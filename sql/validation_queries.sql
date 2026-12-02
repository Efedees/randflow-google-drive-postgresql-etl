-- RANDFlow: Final database validation
-- Purpose: Check record counts, missing values and audit timestamps.

SELECT 'Total customers' AS validation, COUNT(*) AS result
FROM staging.customers

UNION ALL

SELECT 'Total accounts', COUNT(*)
FROM staging.accounts

UNION ALL

SELECT 'Total transactions', COUNT(*)
FROM staging.transactions

UNION ALL

SELECT 'Missing customer emails', COUNT(*)
FROM staging.customers
WHERE email_address IS NULL

UNION ALL

SELECT 'Missing account balances', COUNT(*)
FROM staging.accounts
WHERE opening_balance IS NULL

UNION ALL

SELECT 'Missing transaction amounts', COUNT(*)
FROM staging.transactions
WHERE amount IS NULL

UNION ALL

SELECT 'Missing transaction timestamps', COUNT(*)
FROM staging.transactions
WHERE loaded_at IS NULL;