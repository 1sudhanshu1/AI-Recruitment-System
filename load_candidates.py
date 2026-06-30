import json

file_path = "data/candidates.jsonl"

candidates = []

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        candidate = json.loads(line)
        candidates.append(candidate)

print("Total Candidates :", len(candidates))