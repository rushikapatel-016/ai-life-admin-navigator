
import json

from database import get_connection
from student_repository import create_student_profile, get_student_profile


DEMO_OPPORTUNITIES = [
    {
        "id": "demo-undergraduate-scholarship-001",
        "title": "DEMO ONLY - Undergraduate Scholarship",
        "provider": "Navigator Demo Program",
        "category": "scholarship",
        "description": (
            "A fictional undergraduate scholarship record "
            "for demonstrating the opportunity catalog, "
            "eligibility evaluation, and recommendation features."
        ),
        "location": "India",
        "deadline": None,
        "source_url": None,
        "eligibility_criteria": [
            "Must be an undergraduate student",
            "Must be studying in India",
        ],
        "funding_amount": "Illustrative demo funding only",
        "verification_status": "demo",
        "is_demo": 1,
    },
    {
        "id": "demo-computer-internship-001",
        "title": "DEMO ONLY - Computer Science Internship",
        "provider": "Navigator Demo Program",
        "category": "internship",
        "description": (
            "A fictional computer science internship record "
            "for demonstrating student opportunity matching "
            "and application readiness features."
        ),
        "location": "India",
        "deadline": None,
        "source_url": None,
        "eligibility_criteria": [
            "Must be an undergraduate student",
            "Must be studying computer science or a related field",
        ],
        "funding_amount": "Illustrative demo opportunity only",
        "verification_status": "demo",
        "is_demo": 1,
    },
]


DEMO_PROFILE = {
    "id": "student-demo-001",
    "full_name": "Demo Student",
    "country": "India",
    "state": "Gujarat",
    "education_level": "undergraduate",
    "degree": "Bachelor of Engineering",
    "field_of_study": "Computer Engineering",
    "institution": "Demo Engineering College",
    "current_year": 3,
    "graduation_year": 2027,
    "academic_score": 8.0,
    "academic_score_type": "cgpa",
    "created_at": None,
    "updated_at": None,
}


def seed_demo_opportunities():
    connection = get_connection()

    try:
        for opportunity in DEMO_OPPORTUNITIES:
            connection.execute(
                """
                INSERT OR IGNORE INTO opportunities (
                    id,
                    title,
                    provider,
                    category,
                    description,
                    location,
                    deadline,
                    source_url,
                    eligibility_criteria,
                    funding_amount,
                    verification_status,
                    is_demo
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    opportunity["id"],
                    opportunity["title"],
                    opportunity["provider"],
                    opportunity["category"],
                    opportunity["description"],
                    opportunity["location"],
                    opportunity["deadline"],
                    opportunity["source_url"],
                    json.dumps(opportunity["eligibility_criteria"]),
                    opportunity["funding_amount"],
                    opportunity["verification_status"],
                    opportunity["is_demo"],
                ),
            )

        connection.commit()
        print("Demo opportunity records initialized successfully.")

    finally:
        connection.close()


def seed_demo_profile():
    if get_student_profile(DEMO_PROFILE["id"]) is None:
        create_student_profile(DEMO_PROFILE)
        print("Demo student profile initialized successfully.")
    else:
        print("Demo student profile already exists.")
