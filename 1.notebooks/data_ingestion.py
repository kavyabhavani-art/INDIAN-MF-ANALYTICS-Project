
import pandas as pd
from pathlib import Path

DATA_FOLDER = Path("Data/raw")

csv_files = sorted(DATA_FOLDER.glob("*.csv"))

print("TOTAL CSV FILES:", len(csv_files))

for file in csv_files:
    try:
        df = pd.read_csv(file)

        print("\n" + "=" * 60)
        print("FILE:", file.name)
        print("SHAPE:", df.shape)

        print("\nCOLUMN DATA TYPES:")
        print(df.dtypes)

        print("\nFIRST 5 ROWS:")
        print(df.head())

    except Exception as e:
        print(f"ERROR reading {file.name}: {e}")
