
import json
import re
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

PROFILE_PATH = PROJECT_DIR / "output" / "resume_profile.json"
JOB_PATH = PROJECT_DIR / "jobs" / "sample_job.txt"


# Job skill categories and their alternative keywords
SKILL_CATEGORIES = {
    "automation": {
        "weight": 20,
        "skills": {
            "Playwright": ["playwright"],
            "Selenium": ["selenium"],
            "JavaScript": ["javascript", "js"],
            "TypeScript": ["typescript"],
            "Java": ["java"]
        }
    },
    "testing": {
        "weight": 20,
        "skills": {
            "API Testing": ["api testing", "rest api", "api automation"],
            "Regression Testing": ["regression testing", "regression"],
            "Integration Testing": ["integration testing"],
            "Manual Testing": ["manual testing"],
            "UAT": ["uat", "user acceptance testing"],
            "Exploratory Testing": ["exploratory testing"],
            "End-to-End Testing": ["end-to-end testing", "e2e testing"]
        }
    },
    "tools": {
        "weight": 10,
        "skills": {
            "Jenkins": ["jenkins"],
            "GitHub Actions": ["github actions"],
            "Postman": ["postman"],
            "Jira": ["jira"],
            "qTest": ["qtest"]
        }
    },
    "domains": {
        "weight": 10,
        "skills": {
            "Financial Services": [
                "financial services",
                "financial systems",
                "banking"
            ],
            "Fintech": ["fintech"],
            "iGaming": ["igaming", "online gaming", "sportsbook"],
            "E-commerce": ["e-commerce", "ecommerce"]
        }
    }
}


def calculate_category_score(job_text, profile, category):

    category_data = SKILL_CATEGORIES[category]

    # Collect candidate skills from the profile
    profile_skills = []

    for key in [
        "automation_skills",
        "testing_skills",
        "tools",
        "domains"
    ]:
        profile_skills.extend(profile.get(key, []))

    profile_text = " ".join(profile_skills).lower()

    # Find skills mentioned in the job description
    required_skills = []
    matched_skills = []

    for skill, aliases in category_data["skills"].items():

        if any(alias in job_text for alias in aliases):
            required_skills.append(skill)

            if skill.lower() in profile_text:
                matched_skills.append(skill)

    # If the job does not mention this category,
    # do not penalise the candidate
    if not required_skills:
        return 100, matched_skills, required_skills

    score = len(matched_skills) / len(required_skills) * 100

    return score, matched_skills, required_skills


def analyse_job():

    # Load resume profile
    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        profile = json.load(file)

    # Read job description
    job_text = JOB_PATH.read_text(encoding="utf-8").lower()

    # Category scores
    total_score = 0

    weights = {
        "automation": 20,
        "testing": 20,
        "tools": 10,
        "domains": 10
    }

    print("\n========== JOB MATCH REPORT ==========")

    for category, weight in weights.items():

        score, matched, required = calculate_category_score(
            job_text, profile, category
        )

        total_score += score * weight / 100

        print(f"\n{category.upper()}")
        print(f"Score: {score:.1f}%")
        print(f"Matched: {matched}")
        print(f"Job requirements detected: {required}")

    # Experience matching
    experience_match = re.search(
        r"(\d+)\+?\s+years?",
        job_text
    )

    required_years = (
        int(experience_match.group(1))
        if experience_match else 0
    )

    candidate_years = profile.get("experience_years", 0)

    if required_years:
        experience_score = min(
            candidate_years / required_years * 100, 100
        )
    else:
        experience_score = 100

    total_score += experience_score * 15 / 100

    # Location matching
    location = profile.get("location", "").lower()

    if "stockholm" in job_text and "stockholm" in location:
        location_score = 100
    elif "sweden" in job_text and "sweden" in location:
        location_score = 100
    else:
        location_score = 50

    total_score += location_score * 10 / 100

    # Job title matching
    target_roles = profile.get("target_roles", [])

    first_lines = " ".join(job_text.splitlines()[:5])

    matched_roles = [
        role for role in target_roles
        if role.lower() in first_lines
    ]

    role_score = 100 if matched_roles else 0

    total_score += role_score * 15 / 100

    print("\n========== FINAL RESULTS ==========")
    print(f"Experience required: {required_years} years")
    print(f"Your experience: {candidate_years} years")
    print(f"Matched job titles: {matched_roles}")

    print(f"\nOVERALL MATCH SCORE: {total_score:.1f}%")

    if total_score >= 80:
        print("Recommendation: High match")
    elif total_score >= 65:
        print("Recommendation: Good match")
    elif total_score >= 50:
        print("Recommendation: Partial match")
    else:
        print("Recommendation: Low match")


if __name__ == "__main__":
    analyse_job()
