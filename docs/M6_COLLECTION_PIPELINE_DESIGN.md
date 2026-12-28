
# M6 Collection Pipeline Design

## 1. Objective

Implement a modular, reliable, and testable opportunity collection pipeline that accepts locally supplied opportunity records, validates their structure and content, detects duplicates, and integrates valid records into the existing AI Life-Admin Navigator catalog.

M6 focuses on a controlled local-data workflow. Automated collection from external websites and third-party portals is not implemented in this milestone.

## 2. Technology Stack

- Python
- FastAPI
- SQLite
- Pydantic
- Pytest

The collection pipeline remains part of the existing backend modular monolith.

## 3. Pipeline Architecture

Local Data Payload
    |
    v
Registered Local Data Source
    |
    v
Record Validation
    |
    v
Data Normalization
    |
    v
Duplicate Detection
    |
    v
Catalog Integration
    |
    v
Collection Result and Error Reporting

## 4. Pipeline Components

### 4.1 Local Data Source Registry

Responsibilities:

- Maintain a registry of supported local data sources
- Provide source identification and metadata
- Allow the API to identify registered sources
- Reject requests from unknown sources
- Keep the collection workflow independent of external website access

The current registry contains a local test source used for development and pipeline testing.

External website connectors are not implemented.

### 4.2 Collection API

The collection endpoint accepts:

- A registered source identifier
- A list of opportunity records

The API validates the request structure and passes accepted requests to the collection service.

Unknown source identifiers are rejected.

### 4.3 Record Validation

Responsibilities:

- Check required fields
- Validate field types
- Validate URLs
- Validate date formats
- Identify missing information
- Reject invalid records
- Preserve records that require further review

Invalid records must not enter the catalog automatically.

### 4.4 Data Normalization

Responsibilities:

- Standardize opportunity information
- Normalize text for duplicate comparison
- Preserve source identifiers and source URLs
- Convert collected records into the existing opportunity model
- Maintain compatibility with the existing catalog

Normalization must not alter the meaning of eligibility requirements.

### 4.5 Duplicate Detection

Responsibilities:

- Compare opportunity identifiers
- Compare normalized opportunity titles
- Compare normalized provider names
- Detect duplicates already present in the catalog
- Detect duplicates within the same collection batch
- Avoid inserting duplicate records

Duplicate records are skipped and counted in the collection result.

### 4.6 Catalog Integration

Responsibilities:

- Integrate valid records with the existing opportunity catalog
- Preserve existing API behavior
- Prevent duplicate insertions
- Keep demonstration records distinguishable from collected records
- Mark newly collected records for review where appropriate
- Handle database errors without silently reporting failed insertions as successful

Collected records are not automatically treated as verified opportunities.

## 5. Collection Outcomes

Each collection run reports:

- Source identifier
- Number of records received
- Number of records accepted
- Number of records rejected
- Number of duplicate records
- Error details when applicable
- Collection completion message

The result distinguishes accepted, rejected, and duplicate records.

Database insertion failures are currently counted as rejected records and included in the error details.

## 6. Failure Handling

The pipeline must:

- Handle invalid record structures
- Handle validation failures
- Handle duplicate records
- Handle database insertion errors
- Preserve previously collected records when individual records fail
- Avoid counting duplicate records as accepted records
- Report errors for troubleshooting
- Avoid marking collected records as verified without appropriate evidence

The current implementation processes records individually. A failure affecting one record does not automatically prevent the remaining records from being processed.

## 7. Testing Strategy

Tests verify:

- Valid record acceptance
- Invalid record rejection
- Source attribution
- Collected record review status
- Duplicate detection against existing catalog records
- Duplicate detection within the same batch
- Collection API behavior
- Unknown source rejection
- Local source registry listing
- Source detail retrieval
- Database integration
- Collection error handling

Tests use controlled local fixtures and do not depend on live external websites.

## 8. Security and Reliability

- Accept collection requests only from registered local data sources
- Validate all incoming records
- Treat supplied data as untrusted input
- Avoid collecting private student information
- Avoid storing secrets in source code
- Preserve source attribution
- Prevent duplicate catalog insertion
- Report failures without falsely claiming successful collection

## 9. Implementation Strategy

M6 is implemented incrementally.

1. Create the local data source registry.
2. Implement collection request handling.
3. Validate incoming opportunity records.
4. Normalize data for consistent comparison.
5. Implement duplicate detection.
6. Integrate accepted records with the existing catalog.
7. Handle rejected and duplicate records.
8. Return collection results and error details.
9. Verify the pipeline with automated tests.
10. Document the implementation and its limitations.

External data connectors and automated website collection are optional future development and are not part of the current implementation.

## 10. Completion Criteria

M6 is considered complete when:

- A local data source is registered
- The collection API accepts valid requests
- Unknown sources are rejected
- Records are validated
- Invalid records are rejected safely
- Duplicate records are detected
- Valid records are integrated with the catalog
- Source attribution is preserved
- Collection outcomes are reported accurately
- Collected records remain distinguishable from demonstration data
- Error handling is implemented
- Automated tests pass
- Documentation accurately describes the implementation
- Changes are committed and pushed to GitHub

## 11. Current Status

Current stage: Local Collection Pipeline Implementation

Implemented:

- Local data source registry
- Collection API
- Record validation
- Duplicate detection
- Same-batch duplicate prevention
- Catalog integration
- Collection outcome reporting
- Error handling
- Automated pipeline tests

Latest backend test result:

59 passed, 1 non-blocking deprecation warning.

External website connectors, third-party portal integrations, and automated external data collection are not implemented.

Future external integrations would require separate technical, data-quality, and compliance evaluation and are outside the current M6 scope.
