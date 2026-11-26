
import json
import re
from pathlib import Path

def extract_skills(text):
    base_dir = Path(__file__).resolve().parent.parent
    skills_file = base_dir / "data" / "skills.json"

    with open(skills_file, "r") as file:
        skills_data = json.load(file)

    text = text.lower()

    found_skills = set()

    # Convert alternative skill names into one standard name
    aliases = {
        "natural language processing": "nlp"
    }

    for category, skills in skills_data.items():
        for skill in skills:

            pattern = r'(?<!\w)' + re.escape(skill.lower()) + r'(?!\w)'

            if re.search(pattern, text):
                canonical_skill = aliases.get(skill.lower(), skill.lower())
                found_skills.add(canonical_skill)

    return sorted(found_skills)
