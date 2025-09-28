# feature_extractor.py (Final Verified Version)
import pandas as pd
import math
from collections import Counter

def entropy(s):
    if not isinstance(s, str) or len(s) == 0: return 0.0
    p = Counter(s)
    total = len(s)
    return -sum((v/total) * math.log2(v/total) for v in p.values())

print("Reading raw data from data/metadata.csv...")
df = pd.read_csv("data/metadata.csv", parse_dates=["backup_timestamp"])
df = df.sort_values(["file_id", "backup_timestamp"])

print("Engineering features...")
df['prev_size'] = df.groupby('file_id')['size_bytes'].shift(1)
df['size_delta'] = (df['size_bytes'] - df['prev_size']).fillna(0)
df['prev_checksum'] = df.groupby('file_id')['checksum'].shift(1)
df['checksum_changed'] = (df['checksum'] != df['prev_checksum']).astype(int)
df['time_since_prev'] = (df['backup_timestamp'] - df.groupby('file_id')['backup_timestamp'].shift(1)).dt.total_seconds().fillna(0)
df['entropy'] = df['content'].fillna('').apply(entropy)
ops = {'create': 0.1, 'modify': 0.05, 'delete': 1.0, 'encrypt': 2.5}
df['op_risk'] = df['operation_type'].map(ops).fillna(0.0)
df['prev_user'] = df.groupby('file_id')['user_id'].shift(1)
df['new_user_flag'] = (df['user_id'] != df['prev_user']).astype(int)

# --- DEBUG CHECK ---
print("\n--- Verifying Entropy Calculation ---")
encrypt_sample_entropy = df[df['operation_type'] == 'encrypt']['entropy'].mean()
print(f"Mean entropy for new 'encrypt' events is: {encrypt_sample_entropy:.4f}")
if encrypt_sample_entropy < 7.0:
    print("--- !!! WARNING: ENTROPY IS STILL LOW !!! ---")
else:
    print("--- SUCCESS: Entropy for malicious events is high, as expected. ---")

features_df = df.drop(columns=['content', 'prev_size', 'prev_checksum', 'prev_user'])
output_path = "data/features_metadata.csv"
features_df.to_csv(output_path, index=False)
print(f"\nSuccess! Features saved to {output_path}")