import pandas as pd

df = pd.read_csv("data/features_labeled.csv")
print("Class distribution (is_malicious):")
print(df['is_malicious'].value_counts())
print("\nSample labeled data:")
print(df.head())