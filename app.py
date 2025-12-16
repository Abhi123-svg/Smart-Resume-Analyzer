import streamlit as st
import json

from src.resume_parser import extract_text_from_pdf
from src.text_cleaner import clean_text
from src.skill_extractor import extract_skills
from src.similarity_engine import calculate_similarity
from src.gap_analyzer import analyze_skill_gap
from src.recommender import generate_recommendations

with open("data/skills_database.json") as f:
    SKILLS_DB = json.load(f)

st.set_page_config(page_title="Smart Resume Analyzer")

st.title("📄 Smart Resume Analyzer & Job Matcher")

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume_file and job_description.strip():

        resume_text = extract_text_from_pdf(resume_file)
        cleaned_resume = clean_text(resume_text)
        cleaned_jd = clean_text(job_description)

        score = calculate_similarity(cleaned_resume, cleaned_jd)

        resume_skills = extract_skills(resume_text, SKILLS_DB)
        jd_skills = extract_skills(job_description, SKILLS_DB)

        missing_skills = analyze_skill_gap(resume_skills, jd_skills)
        recommendations = generate_recommendations(score, missing_skills)

        st.metric("Match Percentage", f"{score}%")

        st.subheader("Resume Skills")
        st.write(resume_skills)

        st.subheader("Missing Skills")
        st.write(missing_skills)

        st.subheader("Suggestions")
        for r in recommendations:
            st.write("•", r)
    else:
        st.warning("Upload resume and paste job description.")
