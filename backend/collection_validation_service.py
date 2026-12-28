import hashlib

from pydantic import ValidationError

from collection_models import CollectedOpportunity
from opportunity_models import Opportunity, OpportunityCategory


def generate_opportunity_id(
    source_id: str,
    external_record_id: str,
) -> str:
    identity = f"{source_id}:{external_record_id}"

    digest = hashlib.sha256(
        identity.encode("utf-8")
    ).hexdigest()[:16]

    return f"collected-{digest}"


def validate_collected_record(record: dict) -> dict:
    try:
        collected = CollectedOpportunity.model_validate(record)

        category = OpportunityCategory(
            collected.category.lower()
        )

        opportunity_id = generate_opportunity_id(
            collected.source_id,
            collected.external_record_id,
        )

        opportunity = Opportunity(
            id=opportunity_id,
            title=collected.title,
            provider=collected.provider,
            category=category,
            description=collected.description,
            location=collected.location,
            deadline=collected.deadline,
            source_url=collected.source_url,
            eligibility_criteria=collected.eligibility_criteria,
            funding_amount=collected.funding_amount,
            verification_status="needs_review",
            is_demo=False,
        )

        return {
            "status": "accepted",
            "opportunity": opportunity.model_dump(mode="json"),
            "errors": [],
        }

    except (ValidationError, ValueError) as error:
        return {
            "status": "rejected",
            "opportunity": None,
            "errors": [str(error)],
        }