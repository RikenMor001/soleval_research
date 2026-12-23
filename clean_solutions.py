import json
import re

with open("generated_solutions.json", "r") as file:
    generated_solutions = json.load(file) # read the file and convert it from a json object to a python dictionary to have better flexibility over the data

for task in generated_solutions:

    for index, candidate in enumerate(task["candidates"]):

        # Convert all dictionary keys to lowercase
        candidate = {
            key.lower(): value
            for key, value in candidate.items()
        }

        solution = candidate["solution"].strip()

        # Remove opening Markdown formatting
        solution = re.sub(
            r"^```(?:solidity)?\s*\n",
            "",
            solution,
            flags=re.IGNORECASE
        )

        # Remove closing Markdown formatting
        solution = re.sub(r"\n```$", "", solution)

        candidate["solution"] = solution.strip()

        # Identify responses containing multiple code blocks
        candidate["format_valid"] = "```" not in solution

        task["candidates"][index] = candidate

with open("cleaned_solutions.json", "w") as file:
    json.dump(generated_solutions, file, indent=4) # dump the file back into json object

print("All solutions processed successfully")

print("Total tasks:", len(generated_solutions))

print("Total candidates:", sum(
    len(task["candidates"]) for task in generated_solutions
))

print("Formatting issues:", sum(
    not candidate["format_valid"]
    for task in generated_solutions
    for candidate in task["candidates"]
))