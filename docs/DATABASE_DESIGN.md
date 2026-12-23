# Database Design

## 1. Overview

SQLite is the initial database.

Use migrations to manage schema changes.

## 2. Users

Table: users

Fields:

- id
- account_reference
- created_at

Purpose:

Represents a student account.

## 3. Student Profiles

Table: student_profiles

Fields:

- id
- user_id
- degree
- branch
- semester
- academic_scores
- grading_scale
- skills
- interests
- goals
- location
- created_at
- updated_at

Relationships:

One user has one student profile.

## 4. Sources

Table: sources

Fields:

- id
- name
- base_url
- approval_status
- collection_method
- check_interval
- last_checked_at
- last_success_at
- status

## 5. Opportunities

Table: opportunities

Fields:

- id
- title
- description
- category
- location
- deadline
- status
- data_kind
- last_verified_at
- created_at
- updated_at

Data kinds:

- demo
- collected

Demo records must remain distinguishable from verified records.

## 6. Source Listings

Table: source_listings

Fields:

- id
- source_id
- opportunity_id
- external_id
- source_url
- last_observed_at

Purpose:

Preserve source-specific references when duplicate listings are merged.

## 7. Verification Evidence

Table: verification_evidence

Fields:

- id
- source_listing_id
- observed_at
- evidence_reference
- extracted_fields

Purpose:

Record the source information used to verify listing details.

## 8. Opportunity Changes

Table: opportunity_changes

Fields:

- id
- opportunity_id
- observed_at
- changed_fields
- evidence_id

Purpose:

Track material changes to opportunity information.

## 9. Eligibility Requirements

Table: eligibility_requirements

Fields:

- id
- opportunity_id
- version
- field
- operator
- value
- source_text
- evidence_id

## 10. Eligibility Results

Table: eligibility_results

Fields:

- id
- student_profile_id
- opportunity_id
- requirement_version
- profile_updated_at
- result
- rule_outcomes
- evaluated_at

Results should be recalculated when relevant profile information or requirements change.

## 11. Applications

Table: applications

Fields:

- id
- user_id
- opportunity_id
- status
- submitted_at
- created_at
- updated_at

A student should have at most one tracked application per opportunity.

## 12. Readiness Tasks

Table: readiness_tasks

Fields:

- id
- application_id
- description
- completed_at

## 13. Collection Runs

Table: collection_runs

Fields:

- id
- source_id
- started_at
- finished_at
- status
- error_summary

## 14. Relationships

- User has one student profile.
- User has many applications.
- Opportunity has many requirements.
- Opportunity has many source listings.
- Opportunity has many change records.
- Application has many readiness tasks.
- Source has many collection runs.
- Source listing has many verification records.

## 15. Evolution

Choose concrete field types and indexes during implementation.

Preserve relationships and uniqueness requirements in database migrations.

Consider PostgreSQL when production requirements justify migration.