
from student_models import StudentProfile
from field_matching import matches_field


ELIGIBLE = "Eligible"
INELIGIBLE = "Ineligible"
NEEDS_INFORMATION = "Needs Information"
UNCERTAIN = "Uncertain"


def evaluate_requirement(
    profile_value,
    requirement_value,
    field_name,
    requirement_type="equals",
):
    if requirement_value is None:
        return {
            "field": field_name,
            "status": UNCERTAIN,
            "reason": "The opportunity requirement is not specified.",
        }

    if profile_value is None:
        return {
            "field": field_name,
            "status": NEEDS_INFORMATION,
            "reason": f"Student profile is missing {field_name}.",
        }

    # Convert Enum values to their actual stored values
    if hasattr(profile_value, "value"):
        profile_value = profile_value.value

    if hasattr(requirement_value, "value"):
        requirement_value = requirement_value.value

    try:
        if requirement_type == "equals":

            if field_name == "field_of_study":
                matched = matches_field(
                    profile_value,
                    requirement_value,
                )

                if matched is None:
                    return {
                        "field": field_name,
                        "status": UNCERTAIN,
                        "reason": (
                            "The field comparison is not supported "
                            "by the defined matching rules."
                        ),
                    }

            else:
                matched = (
                    str(profile_value).strip().lower()
                    == str(requirement_value).strip().lower()
                )

        elif requirement_type == "minimum":
            matched = float(profile_value) >= float(requirement_value)

        elif requirement_type == "maximum":
            matched = float(profile_value) <= float(requirement_value)

        else:
            return {
                "field": field_name,
                "status": UNCERTAIN,
                "reason": f"Unsupported requirement type: {requirement_type}.",
            }

    except (ValueError, TypeError):
        return {
            "field": field_name,
            "status": UNCERTAIN,
            "reason": "Requirement values cannot be compared reliably.",
        }

    if matched:
        return {
            "field": field_name,
            "status": ELIGIBLE,
            "reason": f"Student satisfies the {field_name} requirement.",
        }

    return {
        "field": field_name,
        "status": INELIGIBLE,
        "reason": f"Student does not satisfy the {field_name} requirement.",
    }


def evaluate_eligibility(
    profile: StudentProfile,
    requirements: dict,
):
    results = []

    for field_name, requirement in requirements.items():

        if field_name not in StudentProfile.model_fields:
            results.append({
                "field": field_name,
                "status": UNCERTAIN,
                "reason": f"Unsupported profile requirement: {field_name}.",
            })
            continue

        if not isinstance(requirement, dict):
            results.append({
                "field": field_name,
                "status": UNCERTAIN,
                "reason": "Requirement must be a structured object.",
            })
            continue

        requirement_value = requirement.get("value")
        requirement_type = requirement.get("type", "equals")

        profile_value = getattr(profile, field_name)

        result = evaluate_requirement(
            profile_value=profile_value,
            requirement_value=requirement_value,
            field_name=field_name,
            requirement_type=requirement_type,
        )

        results.append(result)

    statuses = [
        result["status"]
        for result in results
    ]

    if INELIGIBLE in statuses:
        overall_status = INELIGIBLE

    elif NEEDS_INFORMATION in statuses:
        overall_status = NEEDS_INFORMATION

    elif UNCERTAIN in statuses:
        overall_status = UNCERTAIN

    else:
        overall_status = ELIGIBLE

    return {
        "profile_id": profile.id,
        "eligibility_status": overall_status,
        "total_requirements": len(results),
        "requirement_results": results,
        "failed_requirements": [
            result for result in results
            if result["status"] == INELIGIBLE
        ],
        "missing_information": [
            result for result in results
            if result["status"] == NEEDS_INFORMATION
        ],
        "uncertain_requirements": [
            result for result in results
            if result["status"] == UNCERTAIN
        ],
    }
