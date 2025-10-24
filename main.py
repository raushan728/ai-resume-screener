import argparse
import json
import os

from parser import parse_resume
from extractor import extract_name, extract_contact_info, extract_skills
from scorer import calculate_score
from config import TECHNICAL_SKILLS

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Resume Screening Tool")
    parser.add_argument('--resume', required=True, help="Path to the resume file")
    parser.add_argument('--jd', required=True, help="Path to the job description file")
    args = parser.parse_args()

    try:
        resume_text = parse_resume(args.resume)
        with open(args.jd, 'r') as f:
            jd_text = f.read()
        name = extract_name(resume_text)
        contact_info = extract_contact_info(resume_text)
        skills = extract_skills(resume_text, TECHNICAL_SKILLS)
        score = calculate_score(resume_text, jd_text)
        output = {
            "fileName": os.path.basename(args.resume),
            "candidateInfo": {
                "name": name,
                "email": contact_info.get('email'),
                "phone": contact_info.get('phone')
            },
            "analysis": {
                "matchScore": f"{score}%",
                "foundSkills": skills,
            }
        }
        base_name = os.path.basename(args.resume)
        file_name_without_ext, _ = os.path.splitext(base_name)
        output_filename = f"{file_name_without_ext}_analysis.json"
        with open(output_filename, 'w') as f:
            json.dump(output, f, indent=4)
        print("--- Analysis Complete ---")
        print(json.dumps(output, indent=4))
        print(f"\n[SUCCESS] Analysis has been saved to the file: {output_filename}")


    except Exception as e:
        print(f"Ek error aa gayi: {e}")

if __name__ == '__main__':
    main()