import pandas as pd

filename = input("Enter CSV file name: ")

try:
    df = pd.read_csv(filename)
    print("\n First 5 rows:")
    print(df.head())
    print("\n Summary statistics:")
    print(df.describe())
except FileNotFoundError:
    print(" CSV file not found!")
except pd.errors.EmptyDataError:
    print(" The CSV file is empty.")