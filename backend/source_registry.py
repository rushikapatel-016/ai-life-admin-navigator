from dataclasses import dataclass


@dataclass(frozen=True)
class SourceRegistration:
    source_id: str
    source_name: str
    collection_method: str
    notes: str


SOURCE_REGISTRY = {
    "m6-test-source": SourceRegistration(
        source_id="m6-test-source",
        source_name="M6 Local Test Data",
        collection_method="manual_test_payload",
        notes="Local development and pipeline testing only.",
    ),
}


def get_registered_source(
    source_id: str,
) -> SourceRegistration | None:
    return SOURCE_REGISTRY.get(source_id)