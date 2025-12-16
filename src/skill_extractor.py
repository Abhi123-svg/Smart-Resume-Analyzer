def extract_skills(text, skills_db):
    text_lower = text.lower()
    return list(set(skill for skill in skills_db if skill.lower() in text_lower))
