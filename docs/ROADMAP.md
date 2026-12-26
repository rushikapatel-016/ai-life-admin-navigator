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
Automated collection from approved external sources, source monitoring, and freshness management remain future work.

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
- Backend automated tests: 26 passed.
- Frontend production build: successful.

### Status
**Complete**

---

## M3 — Application Tracking

### Goals
Allow students to organize and track opportunities they intend to apply for.

### Planned Tasks
- Save opportunities.
- Track application statuses.
- Display application deadlines.
- Create readiness checklists.
- Update task completion.
- Associate application records with student profiles.
- Test application ownership and status changes.

### Completion Criteria
Students can track applications from saving through final outcomes.

### Status
**Not Started**

---

## M4 — Operational Review

### Goals
Improve opportunity data quality and source freshness.

### Planned Tasks
- Improve scheduled collection.
- Monitor collection outcomes.
- Flag stale listings.
- Review uncertain records.
- Evaluate source coverage.
- Improve data quality.
- Track successful verification separately from failed checks.

### Completion Criteria
Source freshness and collection status are visible and maintained.

### Status
**Not Started**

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

### Completion Criteria
AI assistance improves explanations without changing deterministic eligibility outcomes.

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
- Avoid premature ML and infrastructure complexity.
- Validate every milestone with tests and documentation.
