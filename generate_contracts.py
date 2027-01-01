import json
from pathlib import Path

with open("cleaned_solutions.json", "r") as file:
    tasks = json.load(file)

output_directory = Path("evaluation/src/generated")
output_directory.mkdir(parents=True, exist_ok=True)

candidate_directory = Path("evaluation/candidates")
candidate_directory.mkdir(parents=True, exist_ok=True)

reference_count = 0
candidate_count = 0
skipped_count = 0

for task in tasks:

    task_name = task["name"]
    reference_solution = task["reference_solution"]

    parts = task_name.split("_")

    left_size = int(parts[1])
    right_size = int(parts[2])
    return_size = left_size + right_size

    # Generate external wrapper
    wrapper = f"""
    function pack(
        bytes{left_size} left,
        bytes{right_size} right
    ) external pure returns (bytes{return_size}) {{
        return {task_name}(left, right);
    }}
"""

    # Generate reference contract
    reference_contract = f"""
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Reference_{task_name} {{

    {reference_solution}

    {wrapper}

}}
"""

    reference_path = (
        output_directory / f"Reference_{task_name}.sol"
    )

    reference_path.write_text(reference_contract)
    reference_count += 1

    # Generate candidate contracts
    for candidate in task["candidates"]:

        candidate_id = candidate["candidate_id"]

        if not candidate["format_valid"]:
            skipped_count += 1
            continue

        candidate_solution = candidate["solution"]

        candidate_contract = f"""
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_{task_name}_{candidate_id} {{

    {candidate_solution}

    {wrapper}

}}
"""

        candidate_path = (
            candidate_directory /
            f"Candidate_{task_name}_{candidate_id}.sol"
        )

        candidate_path.write_text(candidate_contract)

        candidate_count += 1

        print("Candidate generated:", task_name, candidate_id)

print("\nContract generation completed")
print("Reference contracts:", reference_count)
print("Candidate contracts:", candidate_count)
print("Skipped candidates:", skipped_count)