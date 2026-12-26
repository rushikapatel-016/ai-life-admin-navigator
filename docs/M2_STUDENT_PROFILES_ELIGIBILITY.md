# M2: Student Profiles and Explainable Eligibility

## Status

**Implementation complete — backend tests and frontend production build passed.**

## Objective

Build a student profile system and a transparent eligibility engine that compares student information against structured opportunity requirements.

## 1. Student Profile

Student profiles support:

- Profile ID
- Full name
- Country
- State or region
- Education level
- Degree or course
- Field of study
- Institution
- Current year of study
- Graduation year
- Academic score
- Academic scoring system
- Profile creation timestamp
- Last updated timestamp

Profile data is validated through Pydantic models before processing.

## 2. Profile Management

Implemented API operations:

- Create a student profile
- Retrieve a saved student profile
- Update an existing profile
- Preserve profile creation timestamp during updates
- Refresh profile update timestamp
- Check profile completeness
- Identify missing required profile fields
- Return HTTP 404 for missing profiles
- Return HTTP 409 for duplicate profile creation
- Return HTTP 400 when profile IDs in the URL and request body do not match

Profile completeness currently evaluates eight fields:

- Country
- Education level
- Degree
- Field of study
- Current year
- Graduation year
- Academic score
- Academic score type

## 3. Eligibility Statuses

The eligibility engine supports four statuses:

### Eligible

All evaluated requirements are satisfied, with no missing or uncertain required information.

### Ineligible

At least one known requirement is not satisfied.

### Needs Information

Required student information is missing and prevents reliable evaluation.

### Uncertain

A requirement is unsupported, ambiguous, or cannot be reliably evaluated using available structured rules.

## 4. Eligibility Principles

- Eligibility decisions use deterministic rules.
- Missing information is not assumed to satisfy requirements.
- Unsupported comparisons are flagged.
- Individual requirement results are returned.
- Failed requirements are identified.
- Missing information is identified.
- Uncertain requirements are identified.
- Eligibility and application readiness remain separate concepts.
- Optional AI assistance must not override deterministic eligibility results.

## 5. Requirement Evaluation

The eligibility engine supports comparisons including:

- Equals
- Minimum
- Maximum

Field matching supports exact and case-insensitive matching, along with defined technology and engineering categories.

Unsupported fields and comparisons are marked uncertain rather than guessed.

Opportunity records without structured eligibility requirements return an Uncertain result instead of an automatic Eligible result.

## 6. Privacy and Security

- Student data is stored in the backend database.
- Profile API data is validated.
- Development and testing use fictional student records.
- Database access remains within the backend.
- No authentication or external application submission is included in M2.

## 7. Testing and Validation

Automated backend tests cover:

- Eligibility engine outcomes
- Field matching
- Satisfied requirements
- Failed requirements
- Missing profile information
- Unsupported requirement fields
- Mixed requirement outcomes
- Profile creation
- Duplicate profile handling
- Profile retrieval
- Missing profiles
- Profile updates
- Profile ID mismatch
- Profile completeness
- Backend health endpoints

Latest validation:

- Backend: 26 tests passed
- Frontend: Vite production build succeeded

A Starlette TestClient deprecation warning remains, but it does not affect the successful test result.

## 8. Scope Limitations

The following remain outside the completed M2 scope:

- User accounts and authentication
- Multi-user authorization
- Advanced requirement schemas with mandatory/optional designations and source evidence
- Automated opportunity collection
- Application tracking
- External application submission
- AI-based eligibility decisions

## 9. M2 Completion Criteria

- Student profiles can be created, retrieved, and updated.
- Profile data is validated and persisted.
- Profile completeness can be evaluated.
- Structured eligibility rules can be evaluated deterministically.
- Eligibility outcomes include Eligible, Ineligible, Needs Information, and Uncertain.
- Requirement-level results and explanations are returned.
- Missing and unsupported information is handled explicitly.
- Backend automated tests pass.
- Frontend eligibility integration is functional.
- Frontend production build succeeds.

**M2 is complete.**
