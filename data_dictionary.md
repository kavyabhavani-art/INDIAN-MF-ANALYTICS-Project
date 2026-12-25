# Mutual Fund Analytics - Data Dictionary

## dim_fund

Total Records: 40

| Column Name | Data Type |
|---|---|
| amfi_code | BIGINT |
| fund_house | TEXT |
| scheme_name | TEXT |
| category | TEXT |
| sub_category | TEXT |
| plan | TEXT |
| launch_date | TEXT |
| benchmark | TEXT |
| expense_ratio_pct | FLOAT |
| exit_load_pct | FLOAT |
| min_sip_amount | BIGINT |
| min_lumpsum_amount | BIGINT |
| fund_manager | TEXT |
| risk_category | TEXT |
| sebi_category_code | TEXT |

## dim_date

Total Records: 9

| Column Name | Data Type |
|---|---|
| date_key | TEXT |
| year | INTEGER |
| month | INTEGER |
| day | INTEGER |
| quarter | INTEGER |

## fact_nav

Total Records: 46000

| Column Name | Data Type |
|---|---|
| amfi_code | BIGINT |
| date | TEXT |
| nav | FLOAT |

## fact_aum

Total Records: 90

| Column Name | Data Type |
|---|---|
| date_key | TEXT |
| fund_house | TEXT |
| aum_lakh_crore | REAL |
| aum_crore | REAL |
| num_schemes | INTEGER |

## fact_transactions

Total Records: 32778

| Column Name | Data Type |
|---|---|
| investor_id | TEXT |
| transaction_date | TEXT |
| amfi_code | BIGINT |
| transaction_type | TEXT |
| amount_inr | BIGINT |
| state | TEXT |
| city | TEXT |
| city_tier | TEXT |
| age_group | TEXT |
| gender | TEXT |
| annual_income_lakh | FLOAT |
| payment_mode | TEXT |
| kyc_status | TEXT |

## fact_performance

Total Records: 40

| Column Name | Data Type |
|---|---|
| amfi_code | BIGINT |
| scheme_name | TEXT |
| fund_house | TEXT |
| category | TEXT |
| plan | TEXT |
| return_1yr_pct | FLOAT |
| return_3yr_pct | FLOAT |
| return_5yr_pct | FLOAT |
| benchmark_3yr_pct | FLOAT |
| alpha | FLOAT |
| beta | FLOAT |
| sharpe_ratio | FLOAT |
| sortino_ratio | FLOAT |
| std_dev_ann_pct | FLOAT |
| max_drawdown_pct | FLOAT |
| aum_crore | BIGINT |
| expense_ratio_pct | FLOAT |
| morningstar_rating | BIGINT |
| risk_grade | TEXT |

## aum_by_fund_house

Total Records: 90

| Column Name | Data Type |
|---|---|
| date | TEXT |
| fund_house | TEXT |
| aum_lakh_crore | FLOAT |
| aum_crore | BIGINT |
| num_schemes | BIGINT |

## monthly_sip_inflows

Total Records: 48

| Column Name | Data Type |
|---|---|
| month | TEXT |
| sip_inflow_crore | BIGINT |
| active_sip_accounts_crore | FLOAT |
| new_sip_accounts_lakh | FLOAT |
| sip_aum_lakh_crore | FLOAT |
| yoy_growth_pct | FLOAT |

## category_inflows

Total Records: 144

| Column Name | Data Type |
|---|---|
| month | TEXT |
| category | TEXT |
| net_inflow_crore | BIGINT |

## industry_folio_count

Total Records: 21

| Column Name | Data Type |
|---|---|
| month | TEXT |
| total_folios_crore | FLOAT |
| equity_folios_crore | FLOAT |
| debt_folios_crore | FLOAT |
| hybrid_folios_crore | FLOAT |
| others_folios_crore | FLOAT |

## portfolio_holdings

Total Records: 322

| Column Name | Data Type |
|---|---|
| amfi_code | BIGINT |
| stock_symbol | TEXT |
| stock_name | TEXT |
| sector | TEXT |
| weight_pct | FLOAT |
| market_value_cr | FLOAT |
| current_price_inr | FLOAT |
| portfolio_date | TEXT |

## benchmark_indices

Total Records: 8050

| Column Name | Data Type |
|---|---|
| date | TEXT |
| index_name | TEXT |
| close_value | FLOAT |

