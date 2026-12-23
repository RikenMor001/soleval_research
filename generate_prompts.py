import json

with open("prepared_tasks.json", "r") as file:
    data = json.load(file)

prompts = []

for task in data:
    description = task["description"].split("@notice")[1]
    description = description.split("\n")[0].strip()
    signature = task["reference_solution"].split("{", 1)[0].strip()

    prompt = f"""
Write a Solidity function that satisfies the following requirements.

Task: {description}

Function signature:
{signature}

Return only the solidity function.
"""
    
    prompts.append({
        "name": task["name"],
        "prompt": prompt,
        "reference_solution": task["reference_solution"]
    })

with open("prompts.json", "w") as file:
    json.dump(prompts, file, indent=4)

print("Total prompts: ", len(prompts))
print(prompts[0]["prompt"])