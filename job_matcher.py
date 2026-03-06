import pandas as pd

def match_jobs(resume_skills):

    df = pd.read_csv("data/jobs.csv")

    results = []

    for _, row in df.iterrows():

        job = row["Job Title"]
        job_skills = row["Skills"].lower().split(",")

        matched = list(set(resume_skills) & set(job_skills))
        missing = list(set(job_skills) - set(resume_skills))

        percentage = (len(matched) / len(job_skills)) * 100

        results.append({
            "job": job,
            "percentage": round(percentage,2),
            "missing_skills": missing
        })

    results = sorted(results, key=lambda x: x["percentage"], reverse=True)

    return results[:5]