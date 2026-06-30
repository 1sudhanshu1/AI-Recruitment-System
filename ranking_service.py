from backend.services.candidate_service import get_all_candidates


def rank_candidates(job_description):

    ranked_candidates = []

    jd = job_description.lower()

    for candidate in get_all_candidates():

        score = calculate_score(candidate, jd)

        candidate_skills = [
            skill["name"] for skill in candidate["skills"]
        ]

        matched_skills = []

        for skill in candidate_skills:
            if skill.lower() in jd:
                matched_skills.append(skill)

        reason = (
            f"Matched {len(matched_skills)} skills | "
            f"{candidate['profile']['years_of_experience']} years experience"
        )

        ranked_candidates.append({
            "candidate_id": candidate["candidate_id"],
            "name": candidate["profile"]["anonymized_name"],
            "role": candidate["profile"]["current_title"],
            "experience": candidate["profile"]["years_of_experience"],
            "matched_skills": matched_skills,
            "score": score,
            "reason": reason
        })

    ranked_candidates.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_candidates[:20]


def calculate_score(candidate, jd):

    score = 0

    # -------------------------
    # Skill Match (35 Marks)
    # -------------------------
    matched = 0

    for skill in candidate["skills"]:

        skill_name = skill["name"].lower()

        if skill_name in jd:
            matched += 1

    score += min(matched * 5, 35)

    # -------------------------
    # Experience (20 Marks)
    # -------------------------
    experience = candidate["profile"]["years_of_experience"]

    if experience >= 8:
        score += 20
    elif experience >= 5:
        score += 15
    elif experience >= 3:
        score += 10

    # -------------------------
    # Current Role Match (10)
    # -------------------------
    current_role = candidate["profile"]["current_title"].lower()

    if current_role in jd:
        score += 10

    # -------------------------
    # Open To Work (5)
    # -------------------------
    if candidate["redrob_signals"]["open_to_work_flag"]:
        score += 5

    # -------------------------
    # GitHub Activity (5)
    # -------------------------
    github = candidate["redrob_signals"]["github_activity_score"]

    if github >= 8:
        score += 5
    elif github >= 5:
        score += 3

    # -------------------------
    # Interview Completion (5)
    # -------------------------
    interview = candidate["redrob_signals"]["interview_completion_rate"]

    if interview >= 0.8:
        score += 5
    elif interview >= 0.6:
        score += 3

    # -------------------------
    # Recruiter Response (5)
    # -------------------------
    recruiter = candidate["redrob_signals"]["recruiter_response_rate"]

    if recruiter >= 0.7:
        score += 5
    elif recruiter >= 0.5:
        score += 3

    # -------------------------
    # Profile Completeness (5)
    # -------------------------
    completeness = candidate["redrob_signals"]["profile_completeness_score"]

    if completeness >= 90:
        score += 5
    elif completeness >= 75:
        score += 3

    # -------------------------
    # Career History Bonus (10)
    # -------------------------
    for job in candidate["career_history"]:

        description = job["description"].lower()

        if "python" in description:
            score += 2

        if "spark" in description:
            score += 2

        if "sql" in description:
            score += 2

        if "aws" in description:
            score += 2

        if "backend" in description:
            score += 2

    return min(score, 100)