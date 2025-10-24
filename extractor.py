import re
import spacy
nlp = spacy.load('en_core_web_sm')

def extract_name(text):
    lines = text.split('\n')
    
    for line in lines:
        cleaned_line = line.strip()
        if cleaned_line:
            if '@' not in cleaned_line and 'http' not in cleaned_line and not any(char.isdigit() for char in cleaned_line):
                return cleaned_line
    doc = nlp(text[:200])
    for ent in doc.ents:
        if ent.label_ == 'PERSON':
            return ent.text.strip()
            
    return None

def extract_contact_info(text):
    email = re.search(r'[\w\.-]+@[\w\.-]+', text)
    phone = re.search(r'(?:\+91[\s-]?)?\s*\d{10}\b', text)
    
    return {
        "email": email.group(0).strip() if email else None,
        "phone": phone.group(0).strip() if phone else None
    }

def extract_skills(text, skills_list):
    found_skills = []
    for skill in skills_list:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
            found_skills.append(skill)
    return found_skills