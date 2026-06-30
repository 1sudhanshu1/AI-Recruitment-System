import json

file_path = "data/candidates.jsonl"

candidates = []

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        candidates.append(json.loads(line))

number = int(input("Enter Candidate Number (1-100000): "))

candidate = candidates[number - 1]

print("\n========== Candidate Details ==========")
print("Candidate ID :", candidate["candidate_id"])
print("Name :", candidate["profile"]["anonymized_name"])
print("Current Role :", candidate["profile"]["current_title"])
print("Company :", candidate["profile"]["current_company"])
print("Experience :", candidate["profile"]["years_of_experience"], "Years")
print("Location :", candidate["profile"]["location"])

print("\nSkills:")

for skill in candidate["skills"]:
    print("-", skill["name"])