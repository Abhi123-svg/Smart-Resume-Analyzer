def generate_recommendations(match_score, missing_skills):
    recs = []
    if match_score < 50:
        recs.append("Low match score. Improve keyword alignment.")
    if missing_skills:
        recs.append("Add experience in: " + ", ".join(missing_skills))
    if match_score >= 75:
        recs.append("Strong match. Minor improvements recommended.")
    return recs
