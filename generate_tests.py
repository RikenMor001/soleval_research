import json
from pathlib import Path

with open("cleaned_solutions.json", "r") as file:
    tasks = json.load(file)

test_directory = Path("evaluation/generated_tests")
test_directory.mkdir(parents=True, exist_ok=True)

tests_counted = 0