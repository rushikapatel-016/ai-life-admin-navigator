
from datetime import date

from student_models import StudentProfile
from eligibility_engine import evaluate_eligibility
from profile_service import calculate_profile_completeness


def _normalize(value) -> str:
    """Convert a value into normalized lowercase text."""
    if value is None:
        return ""

    if hasattr(value, "value"):
        value = value.value

    return str(value).strip().lower()


def _get_structured_requirements(opportunity: dict) -> dict:
    """
    Return structured eligibility requirements when available.

    Supports both the requirements dictionary and structured
    eligibility_criteria data without assuming plain text criteria
    can be evaluated reliably.
    """

    requirements = opportunity.get("requirements")

    if isinstance(requirements, dict) and requirements:
        return requirements

    criteria = opportunity.get("eligibility_criteria", [])

    if isinstance(criteria, dict) and criteria:
        return criteria

    return {}


def _calculate_match_score(
    profile: StudentProfile,
    opportunity: dict,
    eligibility: dict,
) -> tuple[int, list[str]]:
    """
    Calculate an explainable relevance score.

    This score represents profile-opportunity relevance.
    It is not an eligibility decision or application readiness score.
    """

    score = 20
    explanations = [
        "The opportunity is included in the student opportunity catalog."
    ]

    opportunity_text = " ".join(
        [
            _normalize(opportunity.get("title")),
            _normalize(opportunity.get("description")),
            _normalize(opportunity.get("location")),
            " ".join(
                _normalize(item)
                for item in opportunity.get("eligibility_criteria", [])
                if isinstance(item, str)
            ),
        ]
    )

    field_of_study = _normalize(profile.field_of_study)

    if field_of_study:
        field_keywords = [
            word for word in field_of_study.split()
            if len(word) >= 3
        ]

        if field_keywords and any(
            keyword in opportunity_text
            for keyword in field_keywords
        ):
            score += 25
            explanations.append(
                "The opportunity information mentions your field of study."
            )

    country = _normalize(profile.country)
    location = _normalize(opportunity.get("location"))

    if country and location and country in location:
        score += 15
        explanations.append(
            "The opportunity location matches your country."
        )

    structured_requirements = _get_structured_requirements(
        opportunity
    )

    if structured_requirements:
        status = eligibility.get("eligibility_status")

        if status == "Eligible":
            score += 25
            explanations.append(
                "Your profile satisfies the available structured "
                "eligibility requirements."
            )

        elif status == "Needs Information":
            score += 10
            explanations.append(
                "Some requirements may match, but more profile "
                "information is needed."
            )

        elif status == "Uncertain":
            score += 5
            explanations.append(
                "Some eligibility requirements cannot be evaluated "
                "reliably yet."
            )

        elif status == "Ineligible":
            explanations.append(
                "Your profile does not satisfy at least one known "
                "mandatory requirement."
            )

    else:
        explanations.append(
            "Structured eligibility requirements are unavailable, "
            "so eligibility could not contribute to the match score."
        )

    score = max(0, min(score, 100))

    return score, explanations


def _build_readiness_suggestions(
    profile: StudentProfile,
    opportunity: dict,
    eligibility: dict,
    completeness: dict,
) -> list[str]:
    """Generate deterministic next steps from stored information."""

    suggestions = []

    if completeness["missing_fields"]:
        suggestions.append(
            "Complete missing profile fields: "
            + ", ".join(completeness["missing_fields"])
            + "."
        )

    if eligibility["eligibility_status"] == "Needs Information":
        missing = eligibility.get("missing_information", [])

        fields = [
            result["field"]
            for result in missing
            if isinstance(result, dict) and result.get("field")
        ]

        if fields:
            suggestions.append(
                "Provide information needed to evaluate these "
                "requirements: "
                + ", ".join(fields)
                + "."
            )

    elif eligibility["eligibility_status"] == "Ineligible":
        suggestions.append(
            "Review failed eligibility requirements before "
            "considering this opportunity."
        )

    elif eligibility["eligibility_status"] == "Uncertain":
        suggestions.append(
            "Confirm unsupported or unclear eligibility criteria "
            "with the opportunity provider."
        )

    else:
        suggestions.append(
            "Review the application instructions and required documents."
        )

    if opportunity.get("deadline"):
        suggestions.append(
            f"Review the listed deadline: {opportunity['deadline']}."
        )
    else:
        suggestions.append(
            "Confirm the application deadline with the official provider."
        )

    if opportunity.get("is_demo", True):
        suggestions.append(
            "This is demo data. Do not treat it as a real opportunity."
        )

    if opportunity.get("verification_status") != "verified":
        suggestions.append(
            "Confirm the opportunity details with its official provider."
        )

    return suggestions


def generate_recommendation(
    profile: StudentProfile,
    opportunity: dict,
) -> dict:
    """
    Generate a single explainable opportunity recommendation.
    """

    requirements = _get_structured_requirements(opportunity)

    if requirements:
        eligibility = evaluate_eligibility(
            profile=profile,
            requirements=requirements,
        )
    else:
        eligibility = {
            "profile_id": profile.id,
            "eligibility_status": "Uncertain",
            "total_requirements": 0,
            "requirement_results": [],
            "failed_requirements": [],
            "missing_information": [],
            "uncertain_requirements": [
                {
                    "reason": (
                        "Structured eligibility requirements "
                        "are unavailable."
                    )
                }
            ],
        }

    completeness = calculate_profile_completeness(profile)

    match_score, explanations = _calculate_match_score(
        profile=profile,
        opportunity=opportunity,
        eligibility=eligibility,
    )

    suggestions = _build_readiness_suggestions(
        profile=profile,
        opportunity=opportunity,
        eligibility=eligibility,
        completeness=completeness,
    )

    return {
        "profile_id": profile.id,
        "opportunity_id": opportunity["id"],
        "opportunity_title": opportunity["title"],
        "provider": opportunity["provider"],
        "category": opportunity["category"],
        "match_score": match_score,
        "match_explanations": explanations,
        "eligibility_status": eligibility["eligibility_status"],
        "eligibility_details": eligibility,
        "profile_completeness": completeness,
        "readiness_suggestions": suggestions,
        "is_demo": opportunity.get("is_demo", True),
        "verification_status": opportunity.get(
            "verification_status",
            "needs_review",
        ),
        "deadline": opportunity.get("deadline"),
        "disclaimer": (
            "The match score is an explainable relevance estimate. "
            "It does not guarantee eligibility, selection, or funding. "
            "Verify opportunity details with the official provider."
        ),
    }


def generate_recommendations(
    profile: StudentProfile,
    opportunities: list[dict],
) -> list[dict]:
    """
    Generate and rank recommendations for a student.

    Higher relevance scores appear first.
    """

    recommendations = [
        generate_recommendation(profile, opportunity)
        for opportunity in opportunities
    ]

    recommendations.sort(
        key=lambda item: (
            item["match_score"],
            item["eligibility_status"] == "Eligible",
        ),
        reverse=True,
    )

    return recommendations
