# labeler.py
import pandas as pd

print("Reading data with features from data/features_metadata.csv...")
df = pd.read_csv("data/features_metadata.csv")

# --- Labeling Strategy ---
# We start by assuming nothing is malicious.
df['is_malicious'] = 0

# Rule 1: Any operation of type 'encrypt' is malicious.
# This is our most direct signal since we injected these.
df.loc[df['operation_type'] == 'encrypt', 'is_malicious'] = 1
print(f"Labeled {df['is_malicious'].sum()} events as malicious based on 'encrypt' operation.")

# Rule 2 (Optional but good): Flag mass-deletions on a single file.
# For example, if a file is deleted 3 or more times, it's suspicious.
del_counts = df[df['operation_type'] == 'delete'].groupby('file_id').transform('size')
suspicious_deletes = (df['operation_type'] == 'delete') & (del_counts >= 3)
df.loc[suspicious_deletes, 'is_malicious'] = 1

output_path = "data/features_labeled.csv"
df.to_csv(output_path, index=False)

print(f"\nSuccess! Labeled data saved to {output_path}")
print(f"Total malicious events labeled: {df['is_malicious'].sum()}")
print("\nHere's a sample of the labeled malicious events:")
print(df[df['is_malicious'] == 1].head())