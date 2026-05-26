from typing import Tuple
from app.preprocessing.text import extract_skills, normalize_text, extract_experience_years


def compute_ats_score(resume_text: str, job_description: str) -> float:
    resume = normalize_text(resume_text)
    job = normalize_text(job_description)

    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job))
    matched_skills = resume_skills.intersection(job_skills)

    skill_score = min(40.0, len(matched_skills) * 12.0 + len(resume_skills) * 2.0)
    keyword_overlap = len(set(resume.split()).intersection(set(job.split())))
    keyword_score = min(40.0, keyword_overlap * 1.5)
    experience_years = extract_experience_years(resume_text)
    experience_score = min(20.0, experience_years * 2.5)

    total_score = skill_score + keyword_score + experience_score
    return round(max(0.0, min(100.0, total_score)), 2)


def summarize_match(resume_text: str, job_description: str) -> Tuple[float, str]:
    score = compute_ats_score(resume_text, job_description)
    return score, "ATS score computed from skills, keywords, and experience." 
