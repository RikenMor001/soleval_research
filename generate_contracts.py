import json
from pathlib import Path

with open("cleaned_solutions.json", "r") as file:
    tasks = json.load(file)

output_directory = Path("evaluation/src/generated")

output_directory.mkdir(parents=True, exist_ok=True)

for task in tasks:
    task_name = task["name"]
    reference_solution = task["reference_solution"]

    # Extract byte sizes from the task name
    parts = task_name.split("_")