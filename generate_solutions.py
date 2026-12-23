
import json
import os
import time

from load_pretrainedModel import client, model_name
from google.genai import types, errors

with open("prompts.json", "r") as file:
    prompts = json.load(file)

output_file = "generated_solutions.json"

# Load previously generated solutions
if os.path.exists(output_file):
    with open(output_file, "r") as file:
        generated_solutions = json.load(file)
else:
    generated_solutions = []

num_candidates = 5

for task in prompts:

    # Check whether this task already exists
    existing_task = next(
        (item for item in generated_solutions
         if item["name"] == task["name"]), 
        None # if the task already exisits, return none and create a new task with the same name and prompt
    )

    if existing_task is None:
        existing_task = {
            "name": task["name"],
            "prompt": task["prompt"],
            "reference_solution": task["reference_solution"],
            "candidates": []
        }

        generated_solutions.append(existing_task)

    candidates = existing_task["candidates"]

    if len(candidates) >= num_candidates:
        print("Skipping completed task:", task["name"])
        continue

    print("Generating solutions for:", task["name"])

    for i in range(len(candidates), num_candidates):

        # Retry failed API requests
        for attempt in range(5):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=task["prompt"],
                    config=types.GenerateContentConfig(
                        temperature=0.7
                    )
                )
                break

            except errors.APIError as e:
                if e.code not in (429, 503) or attempt == 4: # 429 is rate limit exceeded and 503 is service or server unavailable
                    raise

                wait_time = 30 * (2 ** attempt) # This technique is called exponential backoff

                print("API error:", e.code)
                print("Retrying in", wait_time, "seconds")

                time.sleep(wait_time)

        solution = response.text

        if not solution or not solution.strip():
            raise ValueError("Gemini returned an empty response")

        candidates.append({
            "candidate_id": i + 1,
            "solution": solution
        })

        # Save immediately after every candidate
        with open(output_file + ".tmp", "w") as file:
            json.dump(generated_solutions, file, indent=4)

        os.replace(output_file + ".tmp", output_file)

        print("Candidate", i + 1, "generated and saved")

        time.sleep(15)

print("Total tasks:", len(generated_solutions))

print("Total candidates:",
      sum(len(task["candidates"])
          for task in generated_solutions))
