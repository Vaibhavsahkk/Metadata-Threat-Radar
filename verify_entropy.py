# verify_entropy.py
import pandas as pd

print("--- Verifying the entropy of 'encrypt' events ---")
df = pd.read_csv('data/features_metadata.csv')

# Filter for only the rows that are supposed to be malicious
encrypt_events = df[df['operation_type'] == 'encrypt']

if encrypt_events.empty:
    print("ERROR: No 'encrypt' events found in the data!")
else:
    print("Statistics for the 'entropy' of encrypted files:")
    # We are checking the 'entropy' column for these specific events
    print(encrypt_events['entropy'].describe())

print("\n--- Verification Complete ---")
print("Check the 'mean' value above. It should be high (around 7.0 or more).")