
import json
import re
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

PROFILE_PATH = PROJECT_DIR / "output" / "resume_profile.json"
JOBS_DIR = PROJECT_DIR / "jobs" 


# Skill names and alternative ways employers may describe them
SKILL_ALIASES = {
    "Playwright": ["playwright"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "Selenium": ["selenium"],
    "API Testing": ["api testing", "rest api", "api automation"],
    "Functional Testing": ["functional testing"],
    "Integration Testing": ["integration testing"],
    "Regression Testing": ["regression testing"],
    "CI/CD": ["ci/cd", "continuous integration", "continuous delivery"],
    "Agile": ["agile", "scrum"],
    "Financial Services": ["financial services", "banking"],
    "Jenkins": ["jenkins"],
    "GitHub Actions": ["github actions"],
    "SQL": ["sql", "database validation"],
    "AI Testing": ["ai-assisted testing", "ai testing"]
}


def contains_keyword(text, keyword):
    pattern = r"(?<!\w)" + re.escape(keyword.lower()) + r"(?!\w)"
    return re.search(pattern, text.lower()) is not None


def find_matching_profile_skill(profile, skill):

    profile_categories = [
    "automation_skills",
    "testing_skills",
    "tools",
    "domains",
    "methodologies",
    "database_skills",
    "ai_testing_skills"
]

    all_profile_skills = []

    for category in profile_categories:
        all_profile_skills.extend(profile.get(category, []))

    for profile_skill in all_profile_skills:

        if profile_skill.lower() == skill.lower():
            return True

    # Check whether any equivalent skill is in the profile
    aliases = SKILL_ALIASES.get(skill, [])

    for alias in aliases:

        for profile_skill in all_profile_skills:

            if contains_keyword(profile_skill, alias):
                return True

    return False


def analyse_skills(profile, job_text, skills):

    matched = []
    missing = []

    for skill in skills:

        aliases = SKILL_ALIASES.get(skill, [skill.lower()])

        mentioned_in_job = any(
            contains_keyword(job_text, alias)
            for alias in aliases
        )

        if mentioned_in_job:

            if find_matching_profile_skill(profile, skill):
                matched.append(skill)
            else:
                missing.append(skill)

    return matched, missing


def calculate_score(matched, missing):

    total = len(matched) + len(missing)

    if total == 0:
        return 0

    return len(matched) / total * 100


def analyse_job(job_path):

    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        profile = json.load(file)

    job_text = job_path.read_text(encoding="utf-8")

    # Validate job description
    if len(job_text.strip()) < 100:
        print("WARNING: Job description is too short.")

   
    # Extract mandatory and preferred sections

    mandatory_pattern = (
        r"(?:Mandatory Requirements|Required Requirements|"
        r"Required Skills and Experience|Required Qualifications|"
        r"Essential Requirements|What You'll Need|"
        r"What You Bring)(.*?)(?="
        r"Preferred Requirements|Preferred Qualifications|"
        r"Nice to Have|Desirable Skills|"
        r"Responsibilities|Key Responsibilities|"
        r"About the Job|About Us|$)"
    )

    preferred_pattern = (
        r"(?:Preferred Requirements|Preferred Qualifications|"
        r"Nice to Have|Desirable Skills|"
        r"Bonus Qualifications)(.*?)(?="
        r"Responsibilities|Key Responsibilities|"
        r"About the Job|About Us|$)"
    )

    mandatory_section = re.search(
        mandatory_pattern,
        job_text,
        re.IGNORECASE | re.DOTALL
    )

    preferred_section = re.search(
        preferred_pattern,
        job_text,
        re.IGNORECASE | re.DOTALL
    )

    mandatory_text = (
        mandatory_section.group(1).lower()
        if mandatory_section else ""
    )

    preferred_text = (
        preferred_section.group(1).lower()
        if preferred_section else ""
    )

    
    # Identify skills in each section
    mandatory_skills = [
        # Test automation
        "Playwright",
        "Selenium",
        "Test Automation",
        "Automation Framework",
        "Programming",
        "JavaScript",
        "TypeScript",
        "Java",

        # Testing types
        "Manual Testing",
        "Functional Testing",
        "Integration Testing",
        "Regression Testing",
        "API Testing",
        "End-to-End Testing",
        "Exploratory Testing",

        # Technical skills
        "CI/CD",
        "Distributed Systems",
        "Microservices",
        "SQL",

        # Ways of working
        "Agile",
        "Analytical Skills",
        "Communication",
        "Cross-functional Collaboration"
    ]

    preferred_skills = [
        "Financial Services",
        "Trading Systems",
        "Banking",
        "Jenkins",
        "GitHub Actions",
        "AI-assisted Testing",
        "AI Test Planning",
        "Cloud Testing",
        "Container Platforms",
        "Security Testing",
        "Secure Test Data",
        "Security-critical Testing",
        "Pytest"
    ]

    mandatory_matched, mandatory_missing = analyse_skills(
        profile, mandatory_text, mandatory_skills
    )

    preferred_matched, preferred_missing = analyse_skills(
        profile, preferred_text, preferred_skills
    )

    mandatory_score = calculate_score(
        mandatory_matched, mandatory_missing
    )

    preferred_score = calculate_score(
        preferred_matched, preferred_missing
    )

    # Experience matching
    experience_match = re.search(
        r"(\d+)\+?\s+years?",
        job_text,
        re.IGNORECASE
    )

    required_years = (
        int(experience_match.group(1))
        if experience_match else 0
    )

    candidate_years = profile.get("experience_years", 0)

    experience_score = (
        min(candidate_years / required_years * 100, 100)
        if required_years else 100
    )

    # Location matching
    job_lower = job_text.lower()
    profile_location = profile.get("location", "").lower()

    location_score = (
        100
        if (
            "stockholm" in job_lower
            and "stockholm" in profile_location
        )
        or (
            "sweden" in job_lower
            and "sweden" in profile_location
        )
        else 50
    )

        # Job title matching
    target_roles = profile.get("target_roles", [])

    job_title = ""

    for line in job_text.splitlines():
        if line.lower().startswith("job title:"):
            job_title = line.split(":", 1)[1].strip().lower()
            break

  

    title_aliases = {
        "Senior QA Engineer": ["senior qa"],
        "QA Engineer": ["qa engineer"],
        "Senior Test Automation Engineer": [
            "senior test automation",
            "senior qa automation"
        ],
        "Test Automation Engineer": [
            "test automation engineer",
            "qa automation engineer"
        ],
        "SDET": ["sdet"],
        "Software Test Engineer": ["software test engineer"],
        "Quality Assurance Specialist": ["quality assurance specialist"]
    }

    matched_roles = []

    for role in target_roles:
        aliases = title_aliases.get(role, [role.lower()])

        if any(alias in job_title for alias in aliases):
            matched_roles.append(role)

    title_score = 100 if matched_roles else 50

    # Weighted final score
    final_score = (
        mandatory_score * 0.50
        + preferred_score * 0.20
        + experience_score * 0.15
        + location_score * 0.10
        + title_score * 0.05
    )

    print("\n========== ADVANCED JOB MATCH REPORT ==========")

    print("\nMANDATORY REQUIREMENTS")
    print("Matched:", mandatory_matched)
    print("Missing:", mandatory_missing)
    print(f"Score: {mandatory_score:.1f}%")

    print("\nPREFERRED REQUIREMENTS")
    print("Matched:", preferred_matched)
    print("Missing:", preferred_missing)
    print(f"Score: {preferred_score:.1f}%")

    print("\nEXPERIENCE")
    print("Your experience:", candidate_years)
    print("Required experience:", required_years)
    print(f"Score: {experience_score:.1f}%")

    print("\nLOCATION")
    print("Candidate location:", profile_location)
    print(f"Score: {location_score:.1f}%")

    print("\nJOB TITLE")
    print("Matched titles:", matched_roles)
    print(f"Score: {title_score:.1f}%")

    print("\n========== FINAL RESULT ==========")
    print(f"OVERALL MATCH SCORE: {final_score:.1f}%")

    if final_score >= 80:
        print("Recommendation: High match")
    elif final_score >= 65:
        print("Recommendation: Good match")
    elif final_score >= 50:
        print("Recommendation: Partial match")
    else:
        print("Recommendation: Low match")
    return {
        "job_title": job_title,
        "score": final_score,
        "matched_roles": matched_roles,
        "mandatory_missing": mandatory_missing,
        "preferred_missing": preferred_missing
    }

def analyse_multiple_jobs():
    job_files = list(JOBS_DIR.glob("*.txt"))

    if not job_files:
        print("No job descriptions found in the jobs folder.")
        return

    results = []

    for job_path in job_files:
        print("\n\n")
        print("=" * 60)
        print("ANALYSING:", job_path.name)
        print("=" * 60)

        result = analyse_job(job_path)

        if result:
            result["file_name"] = job_path.name
            results.append(result)

    results.sort(key=lambda x: x["score"], reverse=True)

    print("\n\n========== JOB RANKING ==========")

    for index, result in enumerate(results, start=1):
        print(
            f"{index}. {result['file_name']} | "
            f"{result['job_title']} | "
            f"Match: {result['score']:.1f}%"
        )


if __name__ == "__main__":
    analyse_multiple_jobs()
