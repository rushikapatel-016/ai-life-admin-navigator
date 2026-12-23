# Project Instructions

## Purpose

Provide development guidance for AI assistants and contributors working on AI Life-Admin Navigator.

## Before Making Changes

Read:

- README.md
- PRODUCT_SPEC.md
- Relevant files in docs/

Understand the current milestone before implementing changes.

## Technology Stack

Use:

- React with Vite
- Python with FastAPI
- SQLite initially

PostgreSQL may be considered later when deployment needs justify it.

## Development Principles

- Keep the MVP focused.
- Prefer simple architecture.
- Avoid unnecessary dependencies.
- Keep business logic separate from API handlers.
- Keep frontend and backend responsibilities clear.
- Do not implement future milestones without a request.

## Eligibility Rules

- Use documented opportunity requirements.
- Return explainable outcomes.
- Distinguish missing information from uncertainty.
- Never fabricate opportunity details.

## Data Handling

- Preserve source attribution.
- Track verification dates.
- Keep demo data separate from verified opportunities.
- Collect only necessary student information.

## AI Usage

- AI may summarize verified information.
- AI suggestions must be distinguishable from source facts.
- AI must not override deterministic eligibility results.

## Testing

Add tests for:

- Eligibility calculations
- Date handling
- Deduplication
- Application status changes
- Data validation

## Documentation

Update relevant documentation when decisions change.

Record unresolved decisions.

## Scope

Keep changes limited to the requested task.