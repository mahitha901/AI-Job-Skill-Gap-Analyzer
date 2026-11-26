
def compare_skills(resume_skills, job_skills):

    resume_set = set(skill.lower() for skill in resume_skills)
    job_set = set(skill.lower() for skill in job_skills)

    matching_skills = resume_set.intersection(job_set)

    missing_skills = job_set - resume_set

    extra_skills = resume_set - job_set

    if len(job_set) > 0:
        match_score = (len(matching_skills) / len(job_set)) * 100
    else:
        match_score = 0

    return {
        "matching_skills": sorted(matching_skills),
        "missing_skills": sorted(missing_skills),
        "extra_skills": sorted(extra_skills),
        "match_score": round(match_score, 2)
    }
