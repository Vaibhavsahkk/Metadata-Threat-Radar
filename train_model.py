# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, precision_recall_fscore_support
import joblib
import os

print("Reading labeled data from data/features_labeled.csv...")
df = pd.read_csv("data/features_labeled.csv")

# Define which columns are our 'clues' (features) and which is the 'answer' (target)
feat_cols = ['time_since_prev', 'size_delta', 'checksum_changed', 'entropy', 'op_risk', 'new_user_flag']
X = df[feat_cols].fillna(0)
y = df['is_malicious']

# Split the data: 80% for training, 20% for testing
# stratify=y ensures that both train and test sets have a similar proportion of malicious samples
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"Training data shape: {X_train.shape}")
print(f"Testing data shape: {X_test.shape}")

# Initialize the RandomForest model
# class_weight='balanced' is very important here because we have very few malicious examples.
# It tells the model to pay extra attention to the malicious class.
clf = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42, n_jobs=-1)

print("\nTraining the model...")
clf.fit(X_train, y_train)
print("Training complete!")

# Make predictions on the test data (the data the model has never seen)
y_pred = clf.predict(X_test)

# --- Evaluate the model's performance ---
print("\n--- Model Evaluation Report ---")
print(classification_report(y_test, y_pred, target_names=['Normal', 'Malicious']))

# Calculate precision, recall for the 'Malicious' class specifically
precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='binary', pos_label=1)
print(f"Recall for Malicious class: {recall:.2f}")
print("--> This means the model caught {recall:.0%} of the actual threats in the test set.")
print(f"Precision for Malicious class: {precision:.2f}")
print("--> When the model predicted a threat, it was correct {precision:.0%} of the time.")


# --- Save the trained model ---
model_path = "model/rf_mal_detect.joblib"
joblib.dump(clf, model_path)
print(f"\nModel saved successfully to {model_path}")