
-- 1. Top 5 fund houses by latest AUM
SELECT fund_house, aum_crore
FROM fact_aum
WHERE date_key = (SELECT MAX(date_key) FROM fact_aum)
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Monthly average NAV
SELECT strftime('%Y-%m', date) AS month,
       ROUND(AVG(nav), 2) AS avg_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

-- 3. Monthly SIP inflows and YoY growth
SELECT month, sip_inflow_crore, yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;

-- 4. Total transactions by state
SELECT state,
       COUNT(*) AS total_transactions,
       ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- 5. Schemes with expense ratio below 1%
SELECT scheme_name, fund_house, expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;

-- 6. Top 10 schemes by 3-year returns
SELECT scheme_name, fund_house, return_3yr_pct
FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 10;

-- 7. Average returns by category
SELECT category,
       ROUND(AVG(return_1yr_pct), 2) AS avg_1yr_return,
       ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return,
       ROUND(AVG(return_5yr_pct), 2) AS avg_5yr_return
FROM fact_performance
GROUP BY category;

-- 8. Transaction summary by type
SELECT transaction_type,
       COUNT(*) AS transaction_count,
       ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

-- 9. Sector-wise portfolio holdings
SELECT sector,
       ROUND(SUM(weight_pct), 2) AS total_weight_pct,
       ROUND(SUM(market_value_cr), 2) AS total_market_value
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value DESC;

-- 10. Fund house-wise scheme count and average expense ratio
SELECT fund_house,
       COUNT(*) AS scheme_count,
       ROUND(AVG(expense_ratio_pct), 2) AS avg_expense_ratio
FROM dim_fund
GROUP BY fund_house
ORDER BY scheme_count DESC;
