from opportunity_repository import get_all_opportunities


def normalize_text(value: str) -> str:
    return " ".join(value.lower().strip().split())


def find_duplicate_opportunity(
    title: str,
    provider: str,
    opportunity_id: str | None = None,
) -> dict | None:
    existing_opportunities = get_all_opportunities()

    normalized_title = normalize_text(title)
    normalized_provider = normalize_text(provider)

    for opportunity in existing_opportunities:
        existing_id = opportunity.get("id")

        if opportunity_id and existing_id == opportunity_id:
            return opportunity

        existing_title = normalize_text(
            opportunity.get("title", "")
        )

        existing_provider = normalize_text(
            opportunity.get("provider", "")
        )

        if (
            existing_title == normalized_title
            and existing_provider == normalized_provider
        ):
            return opportunity

    return None