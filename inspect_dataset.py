import json
from pathlib import Path

dataset_path = Path("data/dataset.json")

with dataset_path.open("r", encoding = "utf-8") as file:
    data = json.load(file)

print("Dataset type: ", type(data).__name__)

if isinstance(data, list):
    print("Total records: ", len(data))
    if data:
        sample = data[0]

elif isinstance(data, dict):
    print("Top-level keys: ", list(data.keys()))
    sample = next(iter(data.values()), None)
else:
    sample = None

print("\nFirst sample: ")
print(json.dumps(sample, indent=2, ensure_ascii=False)[:4000]) 
