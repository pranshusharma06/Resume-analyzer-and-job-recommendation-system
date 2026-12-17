
import re
from .db import get_connection


def identify_skills(resume_text):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT skill_name FROM master_skills")
    master_skills = [row[0] for row in cursor.fetchall()]

    conn.close()

    # Identify matched skills from the complete resume
    matched_skills = []

    resume_lower = resume_text.lower()

    for skill in master_skills:
        if skill.lower() in resume_lower:
            matched_skills.append(skill)

    # Find the skills section in the resume
    pattern = re.compile(
        r"(?:technical\s+skills|skills)"
        r"\s*[:\-]?\s*(.*?)(?=\n\s*(?:education|"
        r"experience|projects|certifications|"
        r"achievements|objective|summary)\s*[:\-]?\s*\n|$)",
        re.IGNORECASE | re.DOTALL
    )

    section = pattern.search(resume_text)

    unidentified_skills = []

    if section:
        skills_text = section.group(1)

        # Split skills by commas, bullets, semicolons or new lines
        possible_skills = re.split(
            r"[,;|\n•]",
            skills_text
        )

        master_set = {
            skill.lower().strip()
            for skill in master_skills
        }

        for term in possible_skills:

            term = term.strip(" \t:-•")

            if not term:
                continue

            if term.lower() not in master_set:
                unidentified_skills.append(term)

    # Remove duplicates
    matched_skills = list(set(matched_skills))
    unidentified_skills = list(set(unidentified_skills))

    return matched_skills, unidentified_skills
