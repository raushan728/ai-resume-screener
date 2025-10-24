import re

def analyze_jd(jd_text):
    from config import TECHNICAL_SKILLS, SOFT_SKILLS
    all_skills = TECHNICAL_SKILLS + SOFT_SKILLS
    
    required_skills = []
    for skill in all_skills:
        if re.search(r'\b' + re.escape(skill) + r'\b', jd_text, re.IGNORECASE):
            required_skills.append(skill)
    return required_skills

def calculate_score(resume_text, jd_text):
    required_skills = analyze_jd(jd_text)
    
    from extractor import extract_skills
    from config import TECHNICAL_SKILLS
    candidate_skills = extract_skills(resume_text, TECHNICAL_SKILLS)
    
    if not required_skills:
        return 0.0

    matched_skills_count = len(set(candidate_skills) & set(required_skills))
    
    score = (matched_skills_count / len(required_skills)) * 100
    
    return round(score, 2)