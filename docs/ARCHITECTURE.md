# System Architecture

## 1. Overview

The platform uses a modular monolith with a separate background collection process.

## 2. Technology Stack

Frontend:
- React
- Vite

Backend:
- Python
- FastAPI

Database:
- SQLite initially

Future database option:
- PostgreSQL

## 3. Components

### Frontend

Responsibilities:

- Student profile interface
- Opportunity discovery
- Eligibility explanations
- Readiness checklists
- Application tracking
- Freshness indicators

### Backend

Responsibilities:

- API endpoints
- Business logic
- Data validation
- Eligibility evaluation
- Application management
- Source status reporting

### Database

Stores:

- Users and student profiles
- Opportunities
- Source listings
- Eligibility requirements
- Eligibility results
- Applications
- Readiness tasks
- Collection runs
- Verification evidence
- Opportunity changes

### Collection Worker

A separate Python process collects data from approved sources.

Responsibilities:

- Retrieve listings
- Extract information
- Validate records
- Normalize fields
- Identify duplicates
- Preserve evidence
- Record changes
- Track collection outcomes

### Eligibility Engine

Evaluates structured requirements against student profiles.

Returns:

- Eligible
- Ineligible
- Needs Information
- Uncertain

Each result includes supporting explanations.

### AI Assistance

Optional component for explaining evaluated results and suggesting preparation tasks.

AI does not determine eligibility.

## 4. Collection Workflow

1. Confirm source approval.
2. Retrieve listings.
3. Extract fields.
4. Validate information.
5. Normalize dates and locations.
6. Detect duplicates.
7. Preserve source evidence.
8. Record material changes.
9. Publish valid records.
10. Flag uncertain records for review.

## 5. Matching Workflow

1. Load student profile.
2. Load documented requirements.
3. Evaluate each requirement.
4. Determine overall outcome.
5. Return explanations and missing information.
6. Display the result to the student.

## 6. Freshness

Track attempted checks and successful verification separately.

Failed collection attempts do not reset verification dates.

## 7. Failure Handling

Record collection failures.

Retain previously verified information with its original verification date.

Flag stale or unavailable listings for review.

## 8. Deployment Evolution

M0 runs locally.

The initial MVP uses SQLite.

Consider PostgreSQL when deployment requirements or concurrent workloads justify migration.