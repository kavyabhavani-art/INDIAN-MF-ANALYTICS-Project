# Mutual Fund Analytics - Large Cap Funds

## Objective
5 Large Cap Mutual Funds ni compare chesi, evaru best performer oo thelusukovatam.

## Funds Analysed
- HDFC Top 100
- SBI Bluechip
- ICICI Bluechip
- Nippon Large Cap
- Axis Bluechip

## Tools Used
Python, Pandas, Matplotlib, SQL, MFAPI

## Results - 5 Year CAGR
| Fund | 5-Year CAGR |
| --- | --- |
| Nippon Large Cap | 15.35% |
| HDFC Top 100 | 13.18% |
| ICICI Bluechip | 8.51% |
| Axis Bluechip | 6.84% |
| SBI Bluechip | -4.05% |

## Conclusion
**Winner: Nippon Large Cap** - Last 5 years lo Rs.100 invest chesthe Rs.205 ayyindhi.
SBI Bluechip lo data anomaly undhi, dani gurinchi further investigation avasaram.

## Files
- notebooks/fetch_funds.py - Data Download
- notebooks/clean_data.py - Data Cleaning
- notebooks/analysis_5yr.py - Analysis
- notebooks/visualization.py - Graph
- sql/analysis.sql - SQL Queries