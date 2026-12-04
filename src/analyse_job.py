
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

PROFILE_PATH = PROJECT_DIR / "output" / "resume_profile.json"
JOB_PATH = PROJECT_DIR / "jobs" / "sample_job.txt"


def analyse_job():

    # Load your resume profile
    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        profile = json.load(file)

    # Read the job description
    job_description = JOB_PATH.read_text(encoding="utf-8")

    # Convert job description to lowercase
    job_text = job_description.lower()

    # Collect skills from your profile
    candidate_skills = (
        profile["automation_skills"]
        + profile["testing_skills"]
        + profile["tools"]
        + profile["domains"]
    )

    # Find matching skills
    matched_skills = []
    missing_skills = []

    for skill in candidate_skills:

        if skill.lower() in job_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Display results
    print("\n===== JOB ANALYSIS =====")

    print("\nMatched skills:")

    for skill in matched_skills:
        print(f"  + {skill}")

    print("\nOther profile skills not found in this JD:")

    for skill in missing_skills:
        print(f"  - {skill}")

    print("\nTotal matching skills:", len(matched_skills))
    print("Total profile skills checked:", len(candidate_skills))


if __name__ == "__main__":
    analyse_job()
