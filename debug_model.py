# debug_model.py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

print("--- Starting All-in-One Debug Script ---")

# 1. Load the final labeled data that your pipeline created
print("\n[Step 1] Loading data from data/features_labeled.csv...")
try:
    df = pd.read_csv("data/features_labeled.csv")
    print("Data loaded successfully.")
except Exception as e:
    print(f"ERROR: Could not load data. {e}")
    exit()

# 2. Define features and target. We will train on the WHOLE dataset.
feat_cols = ['time_since_prev', 'size_delta', 'checksum_changed', 'entropy', 'op_risk', 'new_user_flag']
X_train = df[feat_cols].fillna(0)
y_train = df['is_malicious']

print(f"\n[Step 2] Training a fresh model on all {len(df)} data points...")
model = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("Model training complete.")

# 3. Define our "Stealthy Attacker" test case
print("\n[Step 3] Preparing the 'Stealthy Attacker' test case...")
test_case_data = {
    'time_since_prev': [15000.0],
    'size_delta': [10.0],
    'checksum_changed': [1],
    'entropy': [7.95],
    'op_risk': [2.5],
    'new_user_flag': [1]
}
test_df = pd.DataFrame(test_case_data)

# 4. Make a prediction directly with the newly trained model
print("\n[Step 4] Making a prediction on the test case...")
prediction = model.predict(test_df)
probability = model.predict_proba(test_df)

print("\n--- DEBUG RESULTS ---")
print(f"Prediction (0=Normal, 1=Malicious): {prediction[0]}")
print(f"Prediction Probabilities ([Normal, Malicious]): {probability[0]}")

is_malicious = bool(prediction[0])
malicious_score = probability[0][1]

if is_malicious and malicious_score > 0.5:
    print("\n✅ SUCCESS: The model correctly identified the threat.")
else:
    print("\n❌ FAILURE: The model FAILED to identify the threat.")