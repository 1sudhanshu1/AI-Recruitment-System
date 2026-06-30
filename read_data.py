import json

file_path = "data/candidates.jsonl"

with open(file_path, "r", encoding="utf-8") as file:
    first_line = file.readline()

candidate = json.loads(first_line)

print("=" * 50)
print("Candidate ID :", candidate["candidate_id"])
print("Name :", candidate["profile"]["anonymized_name"])
print("Current Role :", candidate["profile"]["current_title"])
print("Company :", candidate["profile"]["current_company"])
print("Experience :", candidate["profile"]["years_of_experience"], "Years")
print("Location :", candidate["profile"]["location"])
print("=" * 50)

print("\nSkills")

for skill in candidate["skills"]:
    print("-", skill["name"])