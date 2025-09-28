# final_check.py
import pandas as pd

print("--- Running Final Diagnostic Check ---")

try:
    df = pd.read_csv("data/features_labeled.csv")
except FileNotFoundError:
    print("\nERROR: data/features_labeled.csv not found!")
    print("Please run the pipeline script first: python run_pipeline.py")
    exit()

print("\nStep 1: Checking the final dataset's class distribution...")
print(df['is_malicious'].value_counts())

print("\nStep 2: Filtering for ONLY malicious events (where is_malicious == 1)...")
malicious_df = df[df['is_malicious'] == 1]

if malicious_df.empty:
    print("\n--- !!! CRITICAL ERROR !!! ---")
    print("No malicious events were found in the final labeled data.")
    print("This means there's a problem in the data generation or labeling step.")
else:
    print(f"\nFound {len(malicious_df)} malicious events.")
    print("\nStep 3: Displaying the key 'clues' for the first 5 malicious events:")
    
    columns_to_show = [
        'operation_type',
        'op_risk',
        'entropy',
        'checksum_changed',
        'is_malicious'
    ]
    
    print(malicious_df[columns_to_show].head())

print("\n--- DIAGNOSTIC COMPLETE ---")
print("Look at the table above. For these malicious events, 'op_risk' should be 2.5 and 'entropy' should be high.")