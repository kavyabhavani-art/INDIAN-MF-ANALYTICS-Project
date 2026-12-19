import pandas as pd
import os

raw_folder = "Data/raw"
processed_folder = "Data/processed"

os.makedirs(processed_folder, exist_ok=True)

for file in os.listdir(raw_folder):

    if file.endswith(".csv"):

        path = os.path.join(raw_folder, file)
        df = pd.read_csv(path)

        print("\nDataset:", file)

        # Check duplicates
        print("Duplicates:", df.duplicated().sum())

        # Remove duplicates
        df = df.drop_duplicates()

        # Convert date
        df["date"] = pd.to_datetime(
            df["date"], dayfirst=True, errors="coerce"
        )

        # Convert NAV
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

        # Remove invalid records
        df = df.dropna(subset=["date", "nav"])
        df = df[df["nav"] > 0]

        # Save cleaned data
        df.to_csv(
            os.path.join(processed_folder, file),
            index=False
        )

        print("Cleaned file saved:", file)

print("\nData Cleaning Completed!")