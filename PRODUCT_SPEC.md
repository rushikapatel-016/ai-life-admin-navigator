# Product Specification

## 1. Product Overview

AI Life-Admin Navigator helps college students discover opportunities, understand eligibility, prepare applications, and manage deadlines.

## 2. Target Users

College students seeking:

- Scholarships
- Internships
- Grants
- Competitions
- Educational programs

## 3. Student Profile

Students should be able to provide:

- Degree
- Branch or field of study
- Semester
- Academic scores
- Grading scale
- Skills
- Interests
- Career goals
- General location

Students can update their profiles.

Incomplete profiles should be supported.

Only collect information necessary for product features.

## 4. Opportunity Discovery

Students should be able to:

- Browse opportunities.
- Search by keyword.
- Filter by category.
- Filter by location.
- Filter by deadline.
- View opportunity descriptions.
- View original source links.
- See the last successful verification date.

Fictional opportunities must be labeled DEMO DATA.

## 5. Eligibility Matching

Compare student profile information with documented opportunity requirements.

Supported results:

### Eligible
All mandatory requirements are satisfied.

### Ineligible
At least one mandatory requirement is known to be unmet.

### Needs Information
Required student information is missing.

### Uncertain
A requirement is ambiguous, unsupported, or requires manual interpretation.

Each result should include:

- Overall eligibility status
- Requirement-level outcomes
- Explanation
- Missing information
- Source evidence

A known failed mandatory requirement takes precedence over unresolved requirements.

Do not mark a student eligible while mandatory requirements remain unresolved.

## 6. Student Readiness

Provide preparation checklists based on documented requirements.

Examples:

- Prepare resume
- Collect academic records
- Draft personal statement
- Request references

Students can mark tasks complete.

Readiness and eligibility are separate concepts.

## 7. Application Tracking

Students can save opportunities and track applications.

Supported statuses:

- Saved
- Preparing
- Submitted
- Accepted
- Rejected

Track:

- Opportunity
- Current status
- Deadline
- Submission date
- Preparation progress

## 8. Source Freshness

The system should:

- Record collection attempts.
- Record successful verification dates.
- Identify expired opportunities.
- Flag stale listings.
- Preserve evidence of material changes.
- Flag unavailable sources for review.

Failed checks must not update successful verification dates.

## 9. AI Assistance

AI may:

- Summarize eligibility explanations.
- Suggest preparation tasks.
- Help students understand requirements.

AI must not invent requirements or determine eligibility independently of the rules.

## 10. MVP Scope

The MVP includes:

- Student profiles
- Opportunity catalog
- Collection from a small set of approved sources
- Rule-based eligibility matching
- Readiness checklists
- Application tracking
- Source freshness indicators

## 11. Success Measures

Evaluate:

- Relevant opportunities discovered
- Accuracy of eligibility outcomes
- Accuracy of explanations
- Application completion rate
- Percentage of recently verified listings