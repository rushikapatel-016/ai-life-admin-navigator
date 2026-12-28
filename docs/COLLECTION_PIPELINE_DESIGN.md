
# Local Opportunity Collection Pipeline — Design

## 1. Objective

Build a modular, reliable, and testable collection pipeline that accepts locally supplied opportunity records, validates them, normalizes relevant information, identifies duplicates, preserves source attribution, and integrates valid records into the existing opportunity catalog.

The current implementation focuses on a controlled local-data workflow.

Automated retrieval from external websites and third-party portals is not implemented and is outside the current milestone scope.

## 2. Pipeline Overview

Local Data Payload
    |
    v
Local Source Registry
    |
    v
Collection API
    |
    v
Record Validation
    |
    v
Normalization
    |
    v
Deduplication
    |
    v
Source Attribution
    |
    v
Catalog Integration
    |
    v
Collection Result and Error Reporting

## 3. Main Components

### Source Registry

Implemented in:

`backend/source_registry.py`

Responsibilities:

- Store local source identity.
- Store collection method.
- Store source-specific notes.
- Provide source lookup.
- Reject unregistered source identifiers.

The current registry contains a local test source.

External source approval workflows and automated external connectors are not implemented.

### Source Registry API

Implemented in:

`backend/source_registry_routes.py`

Endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/sources/` | List registered local sources |
| GET | `/sources/{source_id}` | Retrieve local source details |

These endpoints are read-only.

They do not provide a public source approval mechanism.

### Collection API

Implemented in:

`backend/collection_routes.py`

Endpoint:

`POST /collection/run`

Responsibilities:

- Accept a collection request.
- Verify source registration.
- Reject unknown source identifiers.
- Pass valid requests to the collection service.
- Return collection results and errors.

The API accepts supplied records rather than retrieving information from external websites.

### Collection Service

Implemented in:

`backend/collection_service.py`

Responsibilities:

- Process supplied opportunity records.
- Validate each record.
- Normalize information for duplicate comparison.
- Detect duplicates in the existing catalog.
- Detect duplicates within the same collection batch.
- Insert accepted opportunities.
- Track accepted, rejected, and duplicate record counts.
- Report collection errors.

### Collection Models

Implemented in:

`backend/collection_models.py`

Responsibilities:

- Define the collected opportunity structure.
- Validate required fields and field lengths.
- Represent optional information.
- Define collection result information.
- Represent collection counts, messages, and errors.

### Validation Service

Implemented in:

`backend/collection_validation_service.py`

Responsibilities:

- Validate required fields.
- Check field types and formats.
- Validate URLs.
- Validate dates.
- Reject malformed records.
- Convert accepted records into the existing opportunity model.
- Generate stable opportunity identifiers.
- Preserve unknown information instead of inventing values.
- Mark collected records as needing review.

### Deduplication Service

Implemented in:

`backend/collection_deduplication_service.py`

Responsibilities:

- Identify duplicate opportunities.
- Compare normalized titles and providers.
- Compare opportunity identifiers.
- Check for existing catalog records.
- Prevent duplicate catalog insertion.

The current service supports basic identifier-based and title-provider matching.

Advanced cross-source matching and duplicate decision history are not implemented.

### Collection Repository

Implemented in:

`backend/collection_repository.py`

Responsibilities:

- Insert collected opportunities into the existing SQLite catalog.
- Preserve compatibility with the current opportunity database.
- Store collected records as non-demo records.
- Mark newly collected records as needing review.
- Support catalog integration.

### Source Attribution

Current collection records preserve source identity and source URLs through the collection pipeline.

The current implementation does not provide a dedicated persistent collection evidence history.

Future improvements may include:

- Collection attempt timestamps
- Successful verification timestamps
- Source evidence history
- Record-level provenance history

### Catalog Integration

Current implementation:

- Uses the existing opportunity database.
- Inserts validated collected records.
- Avoids creating records marked as demo.
- Marks collected records as needing review.
- Prevents duplicate insertions.

Advanced catalog updates and change history are not implemented.

### Collection Run Monitor

The collection service currently returns:

- Source ID
- Records received
- Records accepted
- Records rejected
- Records identified as duplicates
- Collection completion message
- Collection errors

A persistent collection run history and monitoring dashboard are future improvements.

## 4. Suggested Backend Structure

Current implementation uses modular files inside the existing backend:

backend/
    source_registry.py
    source_registry_routes.py
    collection_routes.py
    collection_service.py
    collection_models.py
    collection_validation_service.py
    collection_deduplication_service.py
    collection_repository.py

This structure preserves the existing backend architecture.

A separate connector package may be introduced in a future milestone if external integration becomes necessary.

Existing modules should be inspected before restructuring.

## 5. Future External Connector Considerations

External connectors are optional future development and are not implemented in the current project.

A future connector may require:

- Source identity
- An appropriate access method
- Opportunity retrieval
- Error handling
- Raw record output
- Source evidence
- Source-specific validation and normalization

Any future external integration must not:

- Invent missing opportunity information
- Mark unverified information as verified
- Bypass access restrictions
- Directly modify student profiles
- Directly modify application tracking records
- Silently delete catalog opportunities

## 6. Collection Safety

- Accept collection requests only from registered local sources.
- Validate incoming records.
- Treat supplied data as untrusted input.
- Report errors.
- Avoid falsely marking collected records as verified.
- Distinguish rejected and duplicate records from accepted records.
- Make repeated collection safe against duplicate insertion.
- Preserve existing catalog records when individual records fail.

## 7. Data Integrity

The pipeline preserves or processes:

- Source identifier
- Source URL
- Official application URL when available
- Opportunity identity
- Known eligibility requirements
- Unknown eligibility requirements
- Verification status
- Collection outcomes

Collected records must not be presented as verified real opportunities until appropriate verification is complete.

The current implementation does not maintain a dedicated collection history or advanced evidence tracking system.

## 8. Testing Strategy

Tests cover:

- Valid record acceptance
- Invalid record rejection
- Non-demo status for collected records
- Stable opportunity identifier behavior
- Duplicate detection against existing records
- Same-batch duplicate prevention
- Registered local source collection
- Unregistered source rejection
- Source registry listing
- Source registry detail retrieval
- Unknown source handling
- Catalog integration

Current backend test suite:

59 passed, 1 non-blocking deprecation warning.

Tests use synthetic records and local test sources.

No tests depend on live external websites.

## 9. Implementation Status

Current Status: M6 LOCAL COLLECTION PIPELINE IMPLEMENTED

Completed:

- Collection models
- Collection validation
- Basic normalization
- Basic deduplication
- Same-batch duplicate prevention
- SQLite catalog insertion
- Collection service
- Collection API
- Local source registry
- Source registry API
- Collection result reporting
- Automated collection pipeline tests

Not implemented:

- External website connectors
- Automated external data retrieval
- Third-party portal integration
- Cross-source advanced deduplication
- Dedicated source attribution history
- Persistent collection run monitoring
- Advanced catalog update history

## 10. Next Action

Complete M6 by:

1. Aligning the remaining documentation with the implemented local-data workflow.
2. Running the complete backend test suite.
3. Building the frontend.
4. Reviewing Git changes for consistency and unintended modifications.
5. Committing and pushing the completed milestone.

External integrations may be considered optional future development but are not required for M6 completion.
