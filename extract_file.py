import json

with open("data/dataset.json", "r") as file:
    data = json.load(file)

tasks = []

for file_path in data:
    for tasks_objects in data[file_path]:
        tasks.append(tasks_objects)

        if len(tasks) == 10:
            break
    
    if len(tasks) == 10:
        break

with open("my_tasks.json", "w") as file:
    json.dump(tasks, file, indent=4)

print("Total tasks: ", len(tasks))
