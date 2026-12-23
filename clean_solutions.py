import json # read and write data
import re # use regular expressions to remove formatting

with open("generated_solutions.json", "r") as file:
    generated_solutions = json.load(file)

for task in generated_solutions:
    for candidates in task["candidates"]:
        solution = candidates["solution"].strip()

        solution = re.sub(
            r"^```(?:solidity)?\s*\n",
            "",
            solution,
            flags=re.IGNORECASE
        )

        solution = re.sub(r"\n```$", "", solution)
        candidates["solution"] = solution.strip()

with open("cleaned_solutions.json", "w") as file:
    json.dump(generated_solutions, file, indent=4)

print("All solutions cleaned successfully")
print("Total tasks: ", len(generated_solutions))
print("Total candidate: ", sum(
    len(task["candidates"] for task in generated_solutions)
))