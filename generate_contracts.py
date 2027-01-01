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

    left_size = int(parts[1])
    right_size = int(parts[2])

    return_size = left_size + right_size

    # generate external wrapper
    wrapper = f"""
    function pack(
        bytes{left_size} left,
        bytes{right_size} right
    ) external pure returns (bytes{return_size}) {{
    return {task_name}(left, right)
    }}
""" 
    reference_contract = f"""
    // SPDX-Lincense-Identifier: MIT
    pragma solidity ^0.8.20;

    contract Reference_Solution{reference_solution} {{
        {reference_solution}
        {wrapper}
    }}
f"""
    
    reference_path = (
        output_directory / f"Reference_{task_name}.sol"
    )

    reference_path.write_text(reference_contract)
    print("Reference generated: ", task_name)

print("All reference contracts generated successfully")