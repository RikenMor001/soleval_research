import json

with open("my_tasks.json", "r") as file:
    data = json.load(file)

prepared_tasks = []

for task in data:
    new_task = {
        "name": task["identifier"],
        "signature": task["signature"],
        "description": task["human_labeled_comment"],
        "reference_solution": task["body"],
        "sol_version": task["sol_version"],
        "context": task["context"],
        "testcase": task["testcase"]
    }

    prepared_tasks.append(new_task)

with open("prepared_tasks.json", "w") as file:
    json.dump(prepared_tasks, file, indent=4)

print("Total tasks prepared: ", len(prepared_tasks))