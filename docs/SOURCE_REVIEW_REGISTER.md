
# Source Review Register

## 1. Objective

Identify trustworthy sources of scholarships, internships, grants, competitions, and educational programs for automated opportunity collection.

The platform must preserve source attribution, data quality, verification status, and source approval controls.

## 2. Initial Scope

- Primary region: India
- Target users: Undergraduate and postgraduate students
- Opportunity types: Scholarships, internships, grants, competitions, and educational programs
- Preferred sources: Official government portals, universities, and opportunity organizers
- Collection principle: Use only reviewed and permitted access methods

## 3. Candidate Sources

| Source | Official URL | Opportunity Type | Data Access Method | Terms Reviewed | Automated Collection Approved |
|---|---|---|---|---|---|
| National Scholarship Portal | https://scholarships.gov.in/ | Scholarships | Not verified | No | No |
| AICTE | https://www.aicte-india.org/ | Student programs and scholarships | Not verified | No | No |
| MyScheme | https://www.myscheme.gov.in/ | Government schemes | Not verified | No | No |
| Official University Websites | Individual official websites | Scholarships and educational programs | Individual review required | No | No |
| Official Internship Providers | Individual official websites | Internships | Individual review required | No | No |
| Official Competition Organizers | Individual official websites | Competitions | Individual review required | No | No |

These are candidate sources only. Their inclusion does not imply that automated access is permitted.

## 4. Source Evaluation Criteria

Before approving a source, verify:

- Official ownership and authenticity of the website
- Terms of use and applicable access restrictions
- Availability of an API, RSS feed, structured dataset, or other permitted access method
- Whether automated collection is explicitly permitted or otherwise authorized
- Available opportunity fields
- Data quality and completeness
- Update frequency
- Collection feasibility and technical stability
- Attribution and citation requirements
- Rate limits and collection frequency restrictions

## 5. Source Approval Process

Each candidate source must pass the following review:

1. Confirm the official source URL.
2. Review applicable terms and access policies.
3. Identify an available collection method.
4. Determine which opportunity fields can be collected.
5. Evaluate reliability and update frequency.
6. Document any restrictions or limitations.
7. Record the approval decision before implementation.
8. Add an approved source registration only after the review is complete.

A source must not be marked approved solely because its website is publicly accessible.

## 6. Collection Method Priority

Preferred collection methods:

1. Official APIs
2. Official structured feeds such as RSS or Atom
3. Official downloadable datasets
4. Other documented and permitted structured access methods
5. HTML parsing only after access permission and technical feasibility have been reviewed

Avoid unauthorized scraping, bypassing access controls, and methods that violate applicable terms.

## 7. Source Registry Implementation

The backend source registry is implemented in:

`backend/source_registry.py`

Each source registration contains:

- `source_id`
- `source_name`
- `source_url`
- `approved_for_collection`
- `collection_method`
- `notes`

The registry currently contains:

| Source ID | Source Name | Approval Status | Collection Method | Purpose |
|---|---|---|---|---|
| m6-test-source | M6 Local Test Source | Approved for local testing only | manual_test_payload | Development and pipeline testing |

The test source uses `https://example.com` and is not a real opportunity provider.

Its approval does not authorize automated collection from any real-world website.

## 8. Source Registry API

The backend provides read-only endpoints for inspecting source registrations.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/sources/` | List registered sources and their approval status |
| GET | `/sources/{source_id}` | Retrieve details of an individual registered source |

The endpoints have been manually verified through Swagger.

Automated tests cover source listing, source details, and unknown-source handling.

These endpoints do not provide a public mechanism to approve sources.

## 9. Collection Approval Enforcement

The collection endpoint:

`POST /collection/run`

checks that:

- The requested source exists in the registry.
- The source is approved for collection.

Unregistered sources are rejected.

Registered but unapproved sources are also rejected.

The current approval enforcement supports local development and testing. Production deployment will require appropriate authentication, authorization, and administrative approval controls.

## 10. Approval Status

No real-world source is currently approved for automated collection.

The local test source is approved exclusively for development and pipeline testing.

All real-world candidate sources remain under review until their access methods, terms, permissions, and collection feasibility have been verified.

## 11. Source Review Record

For every reviewed source, record:

- Source name
- Official URL
- Review date
- Reviewer
- Terms or policy reference
- Collection method
- Available fields
- Expected update frequency
- Technical limitations
- Access restrictions
- Approval decision
- Reason for approval or rejection

## 12. Future Expansion

Potential future source categories:

- International scholarship portals
- Research fellowships
- Graduate programs
- Official university research opportunities
- International internship providers
- Global competitions
- Government-funded educational programs

## 13. Data Integrity Requirements

Collected opportunity data must:

- Preserve the original source URL
- Preserve the official application URL when available
- Avoid inventing missing information
- Distinguish unknown information from verified information
- Preserve original eligibility requirement text
- Flag incomplete or ambiguous records
- Record collection outcomes and timestamps
- Support duplicate detection
- Retain evidence for material changes

## 14. Demo Data Separation

The file `data/opportunities.json` contains fictional DEMO DATA.

Demo records must:

- Be visibly labeled
- Remain distinguishable from real collected records
- Never be presented as verified real opportunities
- Never be used as evidence of successful real-world collection

## 15. M6 Review Status

Current stage: Source Research and Approval

Completed:

- Collection pipeline design
- Collection validation and normalization
- Basic duplicate detection
- Source registry implementation
- Source listing and detail APIs
- Collection approval enforcement
- Swagger verification of source registry endpoints
- Automated source registry tests

Latest backend test result: 59 passed

Pending:

- Research and approval of the first real-world source
- First approved real source connector
- Automated data extraction
- Source attribution and collection history integration
- Catalog and freshness integration
- Final M6 testing, documentation, and GitHub update

Next task: Evaluate candidate sources and identify the first suitable real source connector.

No real-world automated source connector has been approved or implemented at this stage.
