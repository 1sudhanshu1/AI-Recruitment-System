import json

DATASET_PATH = "data/candidates.jsonl"


def get_all_candidates():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        for line in file:
            yield json.loads(line)