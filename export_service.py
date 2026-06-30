import csv
import os

OUTPUT_FOLDER = "outputs"
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, "ranked_candidates.csv")


def export_candidates(candidates):

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Rank",
            "Candidate ID",
            "Name",
            "Role",
            "Score",
            "Experience",
            "Matched Skills",
            "Reason"
        ])

        for index, candidate in enumerate(candidates, start=1):

            writer.writerow([
                index,
                candidate["candidate_id"],
                candidate["name"],
                candidate["role"],
                candidate["score"],
                candidate["experience"],
                ", ".join(candidate["matched_skills"]),
                candidate["reason"]
            ])

    return OUTPUT_FILE