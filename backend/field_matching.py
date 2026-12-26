
# Explicit field-to-category mapping.
# The engine uses only mappings defined here.
# It does not guess academic field relationships.

FIELD_CATEGORIES = {
    "technology": {
        "computer engineering",
        "computer science",
        "information technology",
        "software engineering",
        "data science",
        "artificial intelligence",
        "electronics engineering",
    },
    "engineering": {
        "computer engineering",
        "computer science",
        "information technology",
        "software engineering",
        "mechanical engineering",
        "civil engineering",
        "electrical engineering",
        "electronics engineering",
    },
}


def normalize_field(field):
    if not isinstance(field, str):
        return ""

    return field.strip().lower()


def matches_field(profile_field, required_field):
    profile_field = normalize_field(profile_field)
    required_field = normalize_field(required_field)

    if not profile_field or not required_field:
        return None

    # Exact match
    if profile_field == required_field:
        return True

    # Explicit broad-category matching
    if required_field in FIELD_CATEGORIES:
        return profile_field in FIELD_CATEGORIES[required_field]

    # Unsupported comparison
    return None
