/*
PROJECT: RandFlow
PURPOSE: Financial transaction analysis

This query calculates the number of completed transactions
and their net financial value for each customer segment.

It joins transactions, accounts and customers using their
related IDs so that each transaction can be associated
with the correct customer segment.
*/

SELECT
    c.customer_segment,
    COUNT(*) AS total_transactions,
    ROUND(SUM(t.signed_amount)::numeric, 2) AS net_value
FROM staging.transactions t

-- Connect each transaction to its account
JOIN staging.accounts a
    ON t.account_id = a.account_id

-- Connect each account to its customer
JOIN staging.customers c
    ON a.customer_id = c.customer_id

-- Only analyse successfully completed transactions
WHERE t.status = 'Completed'

-- Group financial results by customer segment
GROUP BY c.customer_segment

-- Display segments with the highest transaction counts first
ORDER BY total_transactions DESC;