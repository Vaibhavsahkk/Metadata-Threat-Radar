# Metadata Threat Radar 📡

I built this real-time API to catch suspicious activity in file backups, like ransomware attacks, by using machine learning to analyze file metadata.

---

##  The Challenge

Spotting a ransomware attack within a massive backup system is a huge challenge for data security companies. You can't just read every single file as it's being backed up—it's too slow. So, I took a different approach.

This project works like a "Smart Security Guard" 👮‍♂️. Instead of looking inside the files, it just watches the activity log—the **metadata**. By analyzing *who* touched a file, *what* they did, and *when*, the system learns what normal behavior looks like and can instantly flag weird patterns that signal a threat.

---

##  What It Does

* **Creates Its Own Data:** Since real ransomware data isn't available, I built a custom script (`metadata_generator.py`) to simulate thousands of realistic file backup histories and inject my own ransomware-style anomalies to train the model.
* **Finds the "Clues":** The system automatically extracts key signals from the raw data, like file entropy (a great way to spot encryption), how risky an operation is, and sudden changes in file size.
* **Predicts Threats in Real-Time:** I used a `RandomForestClassifier` and deployed it with a **FastAPI** backend. This created a robust API that can score any new file event for its potential risk in milliseconds.
* **Easy to Test:** The API comes with an auto-generated interactive dashboard (`/docs`) so anyone can test the model's predictions right from their browser.

---

##  Tech Stack

* **Python**
* **Scikit-learn, Pandas, NumPy** for the machine learning core
* **FastAPI & Uvicorn** for building and serving the API
* **Faker** for realistic data simulation

---

##  How to Get It Running

1.  **Clone the project.**
2.  **Set up a virtual environment:**
    ```bash
    python -m venv venv
    # On Windows: .\venv\Scripts\activate
    # On Mac/Linux: source venv/bin/activate
    ```
3.  **Install the necessary packages:**
    ```bash
    pip install -r requirements.txt 
    ```
4.  **Build the dataset and train the model:**
    This one script does it all.
    ```bash
    python run_pipeline.py
    ```
5.  **Start the live API server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    You'll find the API running at `http://127.0.0.1:8000`.

---

##  How to Use the API

The best way to test the API is through the interactive docs page at `http://127.0.0.1:8000/docs`.

Just go to the `POST /predict` endpoint, click "Try it out," and you can send your own data to see the model's response.

---

## What I Learned

This project was a deep dive into the full lifecycle of an ML system. The biggest challenges were not in the modeling, but in the data and deployment:

* **The "Silent" API Bug:** My biggest hurdle was a bug where the live API gave wrong predictions despite the model performing well in tests. After a long debugging session, I traced the root cause to a subtle flaw in the training data itself—the `entropy` for malicious files was being calculated incorrectly.
* **"Garbage In, Garbage Out":** This experience drove home the point that data integrity is everything. Fixing the data generation pipeline immediately fixed the model.
* **Discovering the Model's Limits:** Through targeted testing, I found that the model was over-reliant on the `op_risk` feature. This taught me the importance of not just building a model, but also understanding its specific weaknesses and potential "blind spots" for new types of attacks.