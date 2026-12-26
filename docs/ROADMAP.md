# AI Life-Admin Navigator — Project Roadmap

## M0 — Technical Foundation

### Goals
Establish the local frontend and backend foundation.

### Completed Tasks
- Initialize React with Vite.
- Initialize Python with FastAPI.
- Establish local SQLite configuration.
- Create the backend health endpoint.
- Connect the frontend to the backend.
- Display backend connection status.
- Establish initial automated tests.
- Verify both applications run locally.
- Prepare the initial GitHub release.

### Status
**Complete**

---

## M1 — Opportunity Catalog

### Goals
Build the opportunity catalog and connect it to the frontend.

### Completed Tasks
- Implement opportunity database storage.
- Create opportunity repository.
- Implement opportunity API endpoints.
- Support opportunity listing and retrieval.
- Support category and search filtering.
- Connect opportunity catalog to the frontend.
- Add clearly labeled demo opportunity data.

### Status
**Implemented**

### Scope Limitations
Automated collection from approved external sources and live source verification are not implemented. Freshness metadata and its monitoring UI were added in M4.

---

## M2 — Student Profiles and Explainable Eligibility

### Goals
Create student profiles and a transparent eligibility evaluation system.

### Completed Tasks
- Define student profile models.
- Implement SQLite profile persistence.
- Implement profile creation, retrieval, and updating.
- Preserve profile creation timestamps during updates.
- Implement profile completeness evaluation.
- Identify missing profile information.
- Implement deterministic eligibility evaluation.
- Support Eligible, Ineligible, Needs Information, and Uncertain outcomes.
- Implement requirement-level results.
- Implement field matching for exact and defined category matches.
- Handle unsupported requirements explicitly.
- Connect eligibility API to opportunity and student profile data.
- Integrate eligibility results into the frontend.
- Add automated profile API tests.
- Validate backend and frontend builds.

### Validation
- Backend automated tests: 26 passed at M2 completion.
- Frontend production build: successful.

### Status
**Complete**

---

## M3 — Application Tracking

### Goals
Allow students to organize and track opportunities they intend to apply for.

### Completed Tasks
- Implement application tracking database storage.
- Associate application records with student profiles and opportunities.
- Prevent duplicate tracking of the same opportunity by a student.
- Implement application creation and retrieval.
- Support application status updates.
- Support application notes.
- Implement application deletion.
- Track submission timestamps when application status changes to Submitted.
- Provide application API endpoints for creating, listing, updating, and deleting records.
- Connect application tracking API to the frontend.
- Add application tracking to the dashboard.
- Display tracked opportunities and application statuses.
- Add status selection and notes editing to the Applications page.
- Add save and remove actions.
- Clearly state that the tracker does not submit applications to external websites.
- Add automated application route tests.
- Validate backend API behavior and frontend production build.

### Implemented Statuses
- Saved
- Preparing
- Ready to Apply
- Submitted
- Accepted
- Rejected
- Withdrawn

### Validation
- Application route tests: 12 passed.
- Full backend automated test suite: 31 passed at M3 completion.
- Manual application API testing through Swagger completed.
- Frontend production build: successful.
- Application Tracker rendered successfully in the local frontend.

### Scope Limitations
Readiness checklists, task completion tracking, external application submission, and advanced application analytics remain future work.

### Status
**Implemented**

---

## M4 — Operational Review and Source Freshness Metadata

### Goals
Introduce operational freshness tracking for opportunity records, expose freshness state through the API, and provide a monitoring interface without claiming live source verification.

### Completed Tasks
- Add source check interval metadata to opportunity records (default: 30 days).
- Track the latest check-attempt timestamp.
- Track the latest successful verification timestamp separately.
- Store source check status and an optional error message.
- Add service operations for recording attempts, successes, and failures.
- Preserve the previous successful verification timestamp when a later check fails.
- Prevent demo opportunities from being recorded as source-checked.
- Prevent source-check recording for opportunities without a source URL.
- Calculate freshness states including demo, never verified, fresh, and stale.
- Add `GET /opportunities/{opportunity_id}/freshness`.
- Add a Source Monitoring frontend page with catalog counts and per-record metadata.
- Display check interval, last attempt, last successful verification, status, and recorded error.
- Clearly disclose that the page shows stored metadata and does not perform live website checks or independently verify opportunity content.
- Add automated source freshness tests.
- Run full backend suite and frontend production build.
- Verify the freshness endpoint through Swagger and the Source Monitoring UI.
- Commit and push M4 to GitHub.

### Validation
- Source freshness tests: 10 passed.
- Full backend automated test suite: 41 passed.
- Frontend production build: successful.
- Dashboard rendering: verified.
- Source Monitoring UI: verified.
- Freshness API through Swagger: HTTP 200 verified.
- Git commit: `49d04f8` (`Complete M4 source freshness monitoring`).
- GitHub push: successful.

One non-fatal Starlette deprecation warning was observed during the full test suite.

### Implemented Scope
M4 stores and displays freshness metadata and operational check records. The service records check outcomes when invoked; it does not itself fetch external websites, schedule checks, collect opportunity listings, or validate live source content.

### Remaining Work
- Research and approve external opportunity data sources and their access terms.
- Implement source-specific fetch or feed integrations.
- Perform real source checks and content validation.
- Preserve source evidence, attribution, and relevant change history.
- Schedule source collection and checks.
- Monitor collection outcomes, source coverage, and data quality.
- Flag and review uncertain or materially changed listings.

### Status
**Implemented — Metadata and monitoring UI**

---

## M5 — Optional AI Assistance

### Goals
Add useful AI assistance while preserving deterministic eligibility decisions.

### Planned Tasks
- Add grounded explanations.
- Suggest preparation tasks.
- Evaluate explanation quality.
- Keep AI suggestions distinct from source facts.
- Prevent AI from overriding eligibility engine outcomes.
- Clearly communicate uncertainty and limitations.

### Completion Criteria
AI assistance improves explanations and preparation guidance without changing deterministic eligibility outcomes.

### Status
**Not Started**

---

## Development Principles

- Build a modular monolith first.
- Keep eligibility evaluation deterministic.
- Never invent opportunity facts.
- Use clearly labeled demo data.
- Prefer approved and attributable data sources.
- Keep application readiness separate from eligibility.
- Keep application tracking separate from external application submission.
- Avoid premature ML and infrastructure complexity.
- Validate every milestone with tests and documentation.
- Document implemented functionality separately from planned features.
- Distinguish recorded freshness metadata from actual live source verification.
