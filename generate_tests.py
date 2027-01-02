import json
from pathlib import Path

with open("cleaned_solutions.json", "r") as file:
    tasks = json.load(file)

test_directory = Path("evaluation/generated_tests")
test_directory.mkdir(parents=True, exist_ok=True)

test_count = 0

for task in tasks:

    task_name = task["name"]

    parts = task_name.split("_")

    left_size = int(parts[1])
    right_size = int(parts[2])
    return_size = left_size + right_size

    for candidate in task["candidates"]:

        if not candidate["format_valid"]:
            continue

        candidate_id = candidate["candidate_id"]

        reference_name = f"Reference_{task_name}"
        candidate_name = f"Candidate_{task_name}_{candidate_id}"
        test_name = f"Test_{task_name}_{candidate_id}"

        test_contract = f"""
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {{Test}} from "forge-std/Test.sol";
import {{{reference_name}}} from "../src/generated/{reference_name}.sol";
import {{{candidate_name}}} from "../candidates/{candidate_name}.sol";

contract {test_name} is Test {{

    {reference_name} referenceContract;
    {candidate_name} candidateContract;

    function setUp() public {{
        referenceContract = new {reference_name}();
        candidateContract = new {candidate_name}();
    }}

    function testFuzz_Correctness(
        bytes{left_size} left,
        bytes{right_size} right
    ) public {{
        bytes{return_size} expected =
            referenceContract.pack(left, right);

        bytes{return_size} actual =
            candidateContract.pack(left, right);

        assertEq(bytes32(expected), bytes32(actual));
    }}
}}
"""

        test_path = test_directory / f"{test_name}.t.sol"

        test_path.write_text(test_contract)

        test_count += 1

        print("Test generated:", test_name)

print("\\nTotal tests generated:", test_count)