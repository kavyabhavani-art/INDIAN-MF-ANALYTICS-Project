import pandas as pd
import os

folder = "Data/raw"

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        print("\n========================")
        print("File:", file)
        print("Shape:", df.shape)

        print("\nFirst 5 rows:")
        print(df.head())

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isnull().sum())

print("\nInspection Completed!")