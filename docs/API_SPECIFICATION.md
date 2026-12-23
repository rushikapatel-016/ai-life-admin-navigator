# API Specification

## 1. Base Path

/api/v1

## 2. Health Check

GET /health

Purpose:

Confirm that the backend is running.

Response includes:

- Service status
- Version

## 3. Student Profiles

GET /students/me

Purpose:

Retrieve the current student's profile.

PATCH /students/me

Purpose:

Update profile information.

## 4. Opportunities

GET /opportunities

Purpose:

List opportunities.

Filters:

- category
- location
- deadline
- status

Use pagination with a limit and cursor.

Return next_cursor when more results are available.

GET /opportunities/{id}

Purpose:

Retrieve opportunity details.

Include source references and verification dates.

## 5. Eligibility

POST /opportunities/{id}/evaluate

Purpose:

Evaluate the current student's eligibility.

GET /opportunities/{id}/eligibility

Purpose:

Retrieve the current student's latest eligibility result.

Response includes:

- Overall result
- Requirement-level outcomes
- Reasons
- Missing information
- Source evidence

## 6. Applications

POST /applications

Purpose:

Save an opportunity as an application.

GET /applications

Purpose:

List the current student's applications.

PATCH /applications/{id}

Purpose:

Update application status.

## 7. Readiness

GET /applications/{id}/tasks

Purpose:

Retrieve preparation tasks.

PATCH /tasks/{id}

Purpose:

Update task completion.

## 8. Sources

GET /sources

Purpose:

List source information.

GET /sources/{id}/status

Purpose:

Retrieve freshness and collection status.

## 9. Identity and Ownership

Profile, application, and readiness operations require a signed-in student.

Student records belong to their respective owners.

The account provider and session approach remain open decisions before implementing account features.

## 10. Errors

Return structured errors with:

- Error code
- Readable message

Distinguish:

- Invalid input
- Unauthenticated requests
- Unavailable records
- Unexpected failures

## 11. Demo Data

Demo records must be clearly identified.

Verified opportunity results must exclude fictional demo records.