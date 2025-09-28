# run_pipeline.py
import os
import glob

print("--- Starting the entire ML pipeline from scratch ---")
print("This will delete old data and the old model, then rebuild everything.")

# --- Step 1: Clean up old generated files ---
print("\n[CLEANUP] Deleting old files...")
# Delete old model
if os.path.exists("model/rf_mal_detect.joblib"):
    os.remove("model/rf_mal_detect.joblib")
    print(" - Deleted old model.")

# Delete old data files in the 'data' folder
files_to_delete = glob.glob("data/*.csv")
for f in files_to_delete:
    os.remove(f)
    print(f" - Deleted old data file: {f}")

# --- Step 2: Define the scripts to run in order ---
pipeline_scripts = [
    "metadata_generator.py",
    "feature_extractor.py",
    "labeler.py",
    "train_model.py"
]

# --- Step 3: Run the entire pipeline ---
for script in pipeline_scripts:
    print(f"\n>>> EXECUTING: {script}")
    # We use os.system to run the command 'python <script_name>'
    result = os.system(f"python {script}")
    if result != 0:
        print(f"\n--- !!! ERROR: The script '{script}' failed! Stopping pipeline. ---")
        exit() # Stop the pipeline if any script fails

print("\n--- ✅ PIPELINE COMPLETED SUCCESSFULLY! ---")
print("A fresh, correctly trained model has been saved.")