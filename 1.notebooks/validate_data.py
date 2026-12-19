
import pandas as pd
from pathlib import Path

# Load datasets
funds = pd.read_csv("Data/raw/01_fund_master.csv")
nav = pd.read_csv("Data/raw/02_nav_history.csv")

# Fund master exploration
fund_houses = sorted(funds["fund_house"].dropna().unique())
categories = sorted(funds["category"].dropna().unique())
sub_categories = sorted(funds["sub_category"].dropna().unique())
risk_categories = sorted(funds["risk_category"].dropna().unique())

# AMFI code validation
master_codes = set(funds["amfi_code"].dropna())
nav_codes = set(nav["amfi_code"].dropna())

missing = master_codes - nav_codes

# Create report
report = []

report.append("DAY 1 - DATA QUALITY REPORT")
report.append("=" * 40)

report.append(f"\nFund master records: {len(funds)}")
report.append(f"NAV history records: {len(nav)}")

report.append("\nUNIQUE FUND HOUSES:")
report.extend(map(str, fund_houses))

report.append("\nCATEGORIES:")
report.extend(map(str, categories))

report.append("\nSUB-CATEGORIES:")
report.extend(map(str, sub_categories))

report.append("\nRISK CATEGORIES:")
report.extend(map(str, risk_categories))

report.append("\nAMFI CODE VALIDATION")
report.append(f"Fund master codes: {len(master_codes)}")
report.append(f"NAV codes: {len(nav_codes)}")
report.append(f"Missing codes: {missing}")
report.append(f"Validation successful: {len(missing) == 0}")

# Missing values and duplicate checks
report.append("\nDATA QUALITY CHECKS")
report.append("=" * 40)

raw_folder = Path("Data/raw")

approved_files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv",
    "SBI_Large_Cap_NAV.csv",
    "HDFC_Large_Cap_NAV.csv",
    "ICICI_Prudential_Large_Cap_NAV.csv",
    "Nippon_India_Large_Cap_NAV.csv",
    "Axis_Large_Cap_NAV.csv"
]

for filename in approved_files:
    df = pd.read_csv(raw_folder / filename)

    report.append(f"\nDataset: {filename}")
    report.append(f"Rows: {len(df)}")
    report.append(f"Missing values: {df.isnull().sum().sum()}")
    report.append(f"Duplicate rows: {df.duplicated().sum()}")

# Save report
output_folder = Path("reports")
output_folder.mkdir(exist_ok=True)

report_path = output_folder / "day1_data_quality_report.txt"
report_path.write_text("\n".join(report), encoding="utf-8")

print("\n".join(report))
print(f"\nReport saved successfully: {report_path}")
