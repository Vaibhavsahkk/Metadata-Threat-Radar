# app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np # We need numpy for data types

app = FastAPI(title="Metadata Threat Radar API")

try:
    model = joblib.load("model/rf_mal_detect.joblib")
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

class Event(BaseModel):
    time_since_prev: float
    size_delta: float
    checksum_changed: int
    entropy: float
    op_risk: float
    new_user_flag: int

# --- THE FINAL FIX IS HERE ---
# Define the exact data types our model was trained on.
# We know these from how we created the features.
CORRECT_DTYPES = {
    'time_since_prev': np.float64,
    'size_delta': np.float64,
    'checksum_changed': np.int64,
    'entropy': np.float64,
    'op_risk': np.float64,
    'new_user_flag': np.int64
}
# --- END OF FIX PART 1 ---

@app.get("/")
def read_root():
    return {"message": "Welcome to the Metadata Threat Radar API!"}

@app.post("/predict")
def predict(e: Event):
    if model is None:
        return {"error": "Model not loaded. Please check server logs."}
            
    feature_order = ['time_since_prev', 'size_delta', 'checksum_changed', 'entropy', 'op_risk', 'new_user_flag']
    input_df = pd.DataFrame([e.dict()])
    input_df_reordered = input_df[feature_order]
    
    # --- THE FINAL FIX IS HERE ---
    # Enforce the correct data types before prediction.
    try:
        input_df_typed = input_df_reordered.astype(CORRECT_DTYPES)
    except Exception as e:
        return {"error": f"Data type conversion failed: {e}"}
    # --- END OF FIX PART 2 ---
    
    # Now, use the correctly typed and ordered DataFrame for prediction
    probability = model.predict_proba(input_df_typed)[:, 1][0]
    prediction = model.predict(input_df_typed)[0]
    
    return {
        "is_malicious": bool(prediction),
        "malicious_score": f"{probability:.4f}",
        "code_version": "v3_final_fix" # Updated version number
    }