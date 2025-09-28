# explain_model.py
import joblib
import pandas as pd

print("Loading the trained model from model/rf_mal_detect.joblib...")
# Load the model that you trained in the previous step
clf = joblib.load("model/rf_mal_detect.joblib")

# These are the feature names in the same order as they were during training
feat_cols = ['time_since_prev', 'size_delta', 'checksum_changed', 'entropy', 'op_risk', 'new_user_flag']

# The model stores the importance of each feature
importances = clf.feature_importances_

# Create a pandas DataFrame to view the features and their importance scores
feature_importance_df = pd.DataFrame({
    'feature': feat_cols,
    'importance': importances
})

# Sort the features by importance (highest to lowest)
feature_importance_df = feature_importance_df.sort_values(by='importance', ascending=False)

print("\n--- Feature Importance Report ---")
print("These are the most important clues our model uses to detect threats:")
print(feature_importance_df)

print(f"\nConclusion: The most important feature is '{feature_importance_df.iloc[0]['feature']}'.")