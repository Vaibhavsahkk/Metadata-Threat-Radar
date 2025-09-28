# metadata_generator.py (Final Verified Version)
import random
import hashlib
import os
from faker import Faker
from datetime import datetime, timedelta
import pandas as pd

fake = Faker()
random.seed(42)

def make_content(base_words=10):
    return fake.sentence(nb_words=base_words)

def checksum_of(s):
    return hashlib.md5(s.encode()).hexdigest()

def simulate_file_history(file_id, start_time, n_backups=5):
    rows = []
    ts = start_time
    base_content = make_content(12)
    for i in range(n_backups):
        content = base_content
        if random.random() < 0.12:
            content = base_content + " " + make_content(5)
        
        rows.append({
            "file_id": file_id, "backup_timestamp": ts, "operation_type": "modify",
            "user_id": fake.user_name(), "source_ip": fake.ipv4_public(), "content": content,
            "size_bytes": len(content.encode('utf-8')), "checksum": checksum_of(content)
        })
        ts = ts + timedelta(hours=random.randint(12, 48))
    return rows

def generate_data(n_files=2000, out_csv="data/metadata.csv"):
    start = datetime.utcnow() - timedelta(days=7)
    all_rows = []
    
    print(f"Simulating normal history for {n_files} files...")
    for fid in range(n_files):
        all_rows.extend(simulate_file_history(f"file-{fid}", start))
    
    print("\nInjecting 50 'encrypt' anomalies with high-entropy content...")
    indices_to_modify = random.sample(range(len(all_rows)), 50)
    for idx in indices_to_modify:
        high_entropy_content = ''.join(random.choices('0123456789abcdef', k=400))
        all_rows[idx]['operation_type'] = 'encrypt'
        all_rows[idx]['content'] = high_entropy_content
        all_rows[idx]['checksum'] = checksum_of(high_entropy_content)
        all_rows[idx]['size_bytes'] = len(high_entropy_content.encode('utf-8'))
    
    df = pd.DataFrame(all_rows)
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    df.to_csv(out_csv, index=False)
    print(f"\nSuccess! Fresh data with correct anomalies written to {out_csv}")

if __name__ == "__main__":
    generate_data()