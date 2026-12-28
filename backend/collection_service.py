
from copy import deepcopy

from collection_deduplication_service import (
    find_duplicate_opportunity,
)
from collection_repository import (
    insert_collected_opportunity,
)
from collection_validation_service import (
    validate_collected_record,
)


def normalize_text(value: str) -> str:
    return " ".join(value.lower().strip().split())


def collect_opportunities(
    source_id: str,
    records: list[dict],
) -> dict:
    received = len(records)
    accepted = 0
    rejected = 0
    duplicates = 0
    errors = []

    batch_ids = set()
    batch_titles = set()

    for index, original_record in enumerate(records, start=1):
        record = deepcopy(original_record)
        record["source_id"] = source_id

        validation = validate_collected_record(record)

        if validation["status"] == "rejected":
            rejected += 1
            errors.append(
                f"Record {index}: {validation['errors']}"
            )
            continue

        opportunity = validation["opportunity"]

        opportunity_id = opportunity["id"]
        normalized_title = normalize_text(
            opportunity["title"]
        )
        normalized_provider = normalize_text(
            opportunity["provider"]
        )

        batch_identity = (
            normalized_title,
            normalized_provider,
        )

        if (
            opportunity_id in batch_ids
            or batch_identity in batch_titles
        ):
            duplicates += 1
            continue

        duplicate = find_duplicate_opportunity(
            title=opportunity["title"],
            provider=opportunity["provider"],
            opportunity_id=opportunity_id,
        )

        if duplicate:
            duplicates += 1
            continue

        try:
            insert_collected_opportunity(opportunity)

            accepted += 1
            batch_ids.add(opportunity_id)
            batch_titles.add(batch_identity)

        except Exception as error:
            rejected += 1
            errors.append(
                f"Record {index}: database error: {error}"
            )

    if rejected:
        message = "Collection completed with some rejected records."
    elif duplicates:
        message = "Collection completed. Duplicate records were skipped."
    else:
        message = "Collection completed successfully."

    return {
        "source_id": source_id,
        "records_received": received,
        "records_accepted": accepted,
        "records_rejected": rejected,
        "records_duplicate": duplicates,
        "message": message,
        "errors": errors,
    }
