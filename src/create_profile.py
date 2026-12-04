
import json
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input and output files
RESUME_TEXT_PATH = PROJECT_DIR / "output" / "resume_text.txt"
PROFILE_PATH = PROJECT_DIR / "output" / "resume_profile.json"


def create_resume_profile():

    # Check whether extracted resume text exists
    if not RESUME_TEXT_PATH.exists():
        print("ERROR: Extracted resume text not found!")
        return

    # Read the extracted resume text
    resume_text = RESUME_TEXT_PATH.read_text(encoding="utf-8")

    # Create a structured profile
    profile = {
        "experience_years": 11,
        "location": "Stockholm, Sweden",
        "target_roles": [
            "Senior QA Engineer",
            "QA Engineer",
            "Test Automation Engineer",
            "Software Test Engineer",
            "Quality Assurance Specialist",
            "Senior Test Automation Engineer",
            "SDET"
        ],
        "automation_skills": [
            "Playwright",
            "JavaScript",
            "TypeScript",
            "Selenium",
            "Java"
        ],
        "testing_skills": [
            "Manual Testing",
            "API Testing",
            "Functional Testing",
            "Integration Testing",
            "Regression Testing",
            "Exploratory Testing",
            "UAT",
            "End-to-End Testing"
        ],
        "tools": [
            "Postman",
            "Jira",
            "qTest",
            "QC",
            "Zephyr",
            "DBVisualizer",
            "Kibana",
            "Confluence",
            "Jenkins",
            "GitHub Actions",
            "GitHub Copilot",
            "Claude",
            "NotebookLM",
            "MCP"
        ],
        "domains": [
            "Fintech",
            "Financial Services",
            "iGaming",
            "E-commerce"
        ],
        "methodologies": [
    "Agile",
    "Scrum",
    "CI/CD",
    "Continuous Integration",
    "Continuous Delivery"
],

"database_skills": [
    "SQL",
    "MySQL",
    "Database Validation"
],

"ai_testing_skills": [
    "AI-assisted Testing",
    "AI-powered Test Planning",
    "GitHub Copilot",
    "Claude",
    "NotebookLM",
    "MCP"
],
        "resume_character_count": len(resume_text)
    }

    # Save the profile as JSON
    PROFILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    PROFILE_PATH.write_text(
        json.dumps(profile, indent=4),
        encoding="utf-8"
    )

    print("Resume profile created successfully!")
    print(f"Saved to: {PROFILE_PATH}")


if __name__ == "__main__":
    create_resume_profile()
