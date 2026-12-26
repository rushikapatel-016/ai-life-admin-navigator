# AI Life-Admin Navigator

### Student Opportunity Intelligence Platform

<p align="center">
  <strong>Discover opportunities. Understand eligibility. Navigate your future.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Portfolio%20MVP-6C63FF?style=for-the-badge" alt="Portfolio MVP"/>
  <img src="https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react&logoColor=black" alt="React"/>
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/M0-Complete-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M1-Implemented-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M2-Complete-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M3-Implemented-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M4-Implemented-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M5-Planned-lightgrey?style=flat-square"/>
</p>

---

## Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and organizing applications.

Students often encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

The platform brings opportunity discovery, transparent eligibility evaluation, application progress tracking, and source-freshness metadata into a structured web application.

The project combines a React frontend, FastAPI REST backend, SQLite persistence, structured student profiles, a deterministic eligibility engine, application tracking, and operational freshness monitoring.

**Current implementation: M0 Technical Foundation, M1 Opportunity Catalog, M2 Student Profiles and Explainable Eligibility, M3 Application Tracking, and M4 Operational Review / Freshness Metadata.**

---

## Key Features

### 1. Opportunity Catalog — M1

- Structured opportunity records
- Scholarships, internships, grants, competitions, and educational programs
- Keyword-based search
- Category-based filtering
- Opportunity details including provider, description, deadline, location, funding, and eligibility criteria
- SQLite persistence and Pydantic validation
- Opportunity retrieval by ID
- React frontend integration
- Clearly identified demo opportunity records

### 2. Student Profile Management — M2

- Student profile creation, retrieval, and updating
- Education level and degree information
- Field of study and institution details
- Current academic year and graduation year
- Academic score and score type
- SQLite persistence and Pydantic model validation

### 3. Profile Completeness Analysis — M2

- Evaluation of required profile fields
- Missing information identification
- Completed and required field counts
- Completeness percentage
- Complete or incomplete profile status

### 4. Explainable Eligibility Engine — M2

A deterministic rule-based engine evaluates student information against structured opportunity requirements.

- Eligibility evaluation using student profiles
- Requirement-level evaluation results
- Equality, minimum, and maximum comparisons
- Academic field matching
- Missing student information detection
- Unsupported requirement identification
- Explicit unknown requirement handling
- Transparent eligibility explanations
- Structured API responses

#### Eligibility Outcomes

| Status | Description |
|---|---|
| Eligible | All evaluated mandatory requirements are satisfied |
| Ineligible | At least one known mandatory requirement is not satisfied |
| Needs Information | Required student information is missing |
| Uncertain | Requirements cannot be reliably evaluated |

The system does not assume unknown mandatory requirements are satisfied.

### 5. Application Tracking — M3

- Save opportunities to an application tracker
- Associate application records with student profiles
- Retrieve tracked applications
- Prevent duplicate tracking of the same opportunity by a student
- Update application status and notes
- Remove tracked applications
- Record submission timestamps when an application is marked Submitted
- Display tracked applications and progress in the frontend
- Manage application status through the user interface
- Display tracked application counts on the dashboard

#### Supported Application Statuses

| Status | Purpose |
|---|---|
| Saved | Opportunity has been saved for consideration |
| Preparing | Student is preparing an application |
| Ready to Apply | Preparation is complete |
| Submitted | Student has submitted the application externally |
| Accepted | Application has been accepted |
| Rejected | Application was rejected |
| Withdrawn | Student withdrew the application |

**Application Tracking does not submit applications to external websites.** It records and organizes student-managed application progress.

### 6. Operational Review and Source Freshness — M4

The platform stores and displays freshness metadata for catalog opportunities.

- Freshness fields stored with opportunity records
- Configurable source-check interval (default: 30 days)
- Last check attempt timestamp
- Last successful verification timestamp
- Source-check status and recorded error
- Fresh, stale, never-verified, and demo freshness states
- API endpoint to retrieve an opportunity's freshness state
- Source Monitoring page with catalog-level freshness counts and record details
- Demo opportunities excluded from source-check recording operations
- Failed checks preserve the previous successful verification timestamp
- Clear UI disclosure that metadata tracking is not live website verification

**M4 currently tracks freshness metadata and presents operational status. It does not automatically visit source websites, collect listings, or independently verify their content.**

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Frontend Build Tool | Vite |
| Backend Language | Python |
| Backend Framework | FastAPI |
| API Architecture | REST |
| Database | SQLite |
| Data Validation | Pydantic |
| Testing Framework | Pytest |
| Version Control | Git |
| Repository Hosting | GitHub |

### Engineering Approach

The application follows a modular monolithic architecture with separate API routes, business logic, data models, and database repositories. This keeps the MVP maintainable while providing a foundation for future expansion.

---

## System Architecture

```text
                         STUDENT
                            |
                            v
                     REACT FRONTEND
                         (Vite)
                            |
                         REST API
                            |
                            v
                     FASTAPI BACKEND
                            |
       +--------------------+--------------------+
       |          |         |         |         |
       v          v         v         v         v
  OPPORTUNITY  STUDENT  ELIGIBILITY APPLICATION FRESHNESS
    CATALOG    PROFILE    ENGINE    TRACKING   SERVICE
       |          |         |         |         |
       +----------+---------+---------+---------+
                            |
                            v
                      SQLITE DATABASE
                            |
                            v
             FUTURE APPROVED DATA SOURCES
```

---

## Project Structure

```text
ai-life-admin-navigator/
|
|-- backend/
|   |-- tests/
|   |   |-- conftest.py
|   |   |-- test_health.py
|   |   |-- test_opportunities.py
|   |   |-- test_student_profiles.py
|   |   |-- test_application_routes.py
|   |   |-- test_source_freshness.py
|   |
|   |-- database.py
|   |-- init_database.py
|   |-- main.py
|   |-- pytest.ini
|   |-- requirements.txt
|   |
|   |-- opportunity_models.py
|   |-- opportunity_repository.py
|   |-- opportunity_routes.py
|   |-- source_freshness_service.py
|   |
|   |-- student_models.py
|   |-- student_repository.py
|   |-- student_routes.py
|   |-- profile_service.py
|   |
|   |-- eligibility_engine.py
|   |-- eligibility_routes.py
|   |-- field_matching.py
|   |
|   |-- application_models.py
|   |-- application_repository.py
|   |-- application_service.py
|   |-- application_routes.py
|
|-- data/
|   |-- ELIGIBILITY_ENGINE_DESIGN.md
|   |-- opportunities.json
|
|-- docs/
|   |-- API_SPECIFICATION.md
|   |-- ARCHITECTURE.md
|   |-- DATABASE_DESIGN.md
|   |-- DATA_SOURCE_STRATEGY.md
|   |-- M2_STUDENT_PROFILES_ELIGIBILITY.md
|   |-- ROADMAP.md
|   |-- SECURITY_AND_PRIVACY.md
|
|-- frontend/
|   |-- public/
|   |-- src/
|   |   |-- App.jsx
|   |   |-- App.css
|   |   |-- api.js
|   |   |-- main.jsx
|   |   |-- index.css
|   |
|   |-- index.html
|   |-- package.json
|   |-- package-lock.json
|   |-- vite.config.js
|
|-- .gitignore
|-- AGENTS.md
|-- PRODUCT_SPEC.md
|-- README.md
```

---

## API Overview

The backend exposes REST endpoints through FastAPI.

### General

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API root information |
| GET | `/health` | Backend health check |

### Opportunity Catalog

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/opportunities/` | Retrieve opportunity catalog |
| GET | `/opportunities/?category=scholarship` | Filter by category |
| GET | `/opportunities/?search=keyword` | Search opportunities |
| GET | `/opportunities/{opportunity_id}` | Retrieve opportunity by ID |
| GET | `/opportunities/{opportunity_id}/freshness` | Retrieve recorded freshness metadata |

### Student Profiles

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/students/` | Create student profile |
| GET | `/students/{profile_id}` | Retrieve student profile |
| PUT | `/students/{profile_id}` | Update student profile |
| GET | `/students/{profile_id}/completeness` | Calculate profile completeness |

### Eligibility

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/eligibility/{profile_id}/{opportunity_id}` | Evaluate student eligibility |

### Application Tracking

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/applications/` | Create tracked application |
| GET | `/applications/student/{student_profile_id}` | Retrieve student applications |
| PUT | `/applications/{application_id}` | Update application status or notes |
| DELETE | `/applications/{application_id}` | Remove tracked application |

Interactive API documentation is available through FastAPI Swagger UI at `/docs` when the backend is running.

---

## Installation and Local Setup

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Git
- Visual Studio Code or another code editor

### 1. Clone the Repository

```powershell
git clone https://github.com/rushikapatel-016/ai-life-admin-navigator.git
cd ai-life-admin-navigator
```

### 2. Setup Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python init_database.py
python -m uvicorn main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

Swagger API Documentation: `http://127.0.0.1:8000/docs`

Health Endpoint: `http://127.0.0.1:8000/health`

### 3. Setup Frontend

Open a second terminal from the project root:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

---

## Testing and Validation

Backend automated tests use Pytest. Run the complete test suite from the project root:

```powershell
pytest .\backend\tests -v
```

### Test Coverage

- Backend health and database connection
- Opportunity API listing and retrieval
- Opportunity search and category filtering
- Empty catalog behavior
- Student profile creation, retrieval, and updating
- Duplicate profile rejection
- Profile completeness calculation
- Application creation, retrieval, and duplicate prevention
- Application status updates and submission timestamp behavior
- Invalid application status handling
- Application deletion and missing record handling
- Source freshness attempt, success, and failure recording
- Preservation of prior successful verification after a failed check
- Demo and missing-source protections
- Fresh, stale, and never-verified freshness states

### Latest Recorded Validation — M4

| Validation | Result |
|---|---|
| Full backend automated test suite | 41 passed |
| Source freshness tests | 10 passed |
| Frontend production build | Successful |
| Dashboard rendering | Verified |
| Source Monitoring UI | Verified |
| Backend connection | Verified |
| Freshness API via Swagger | HTTP 200 verified |
| Git commit | `49d04f8` |
| GitHub push | Successful |

One non-fatal Starlette deprecation warning was observed during backend testing.

---

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Technical Foundation | Complete |
| M1 | Opportunity Catalog | Implemented |
| M2 | Student Profiles and Explainable Eligibility | Complete |
| M3 | Application Tracking | Implemented |
| M4 | Operational Review and Source Freshness Metadata | Implemented |
| M5 | Optional AI Assistance | Planned |

### M4 — Implemented Scope

- Added freshness metadata fields to opportunity records
- Added service functions to record check attempts, successes, and failures
- Added freshness-state evaluation
- Added API endpoint for opportunity freshness
- Added Source Monitoring frontend page
- Added automated tests for freshness behavior
- Preserved previous successful verification time when a later check fails

### M4 — Remaining Scope

- Research and approve external opportunity data sources
- Implement source-specific retrieval and collection workflows
- Perform actual website or feed checks
- Validate source content and preserve verification evidence
- Schedule collection and freshness checks
- Monitor collection outcomes and data quality
- Review uncertain or changed records

### M5 — Optional AI Assistance

- Add grounded requirement explanations
- Suggest application preparation tasks
- Evaluate explanation quality
- Keep AI suggestions distinct from source facts
- Prevent AI from overriding eligibility engine outcomes
- Clearly communicate uncertainty and limitations

AI assistance will remain separate from deterministic eligibility evaluation and will not override eligibility engine outcomes.

---

## Current Limitations

The current implementation is an evolving MVP.

- The opportunity catalog currently contains demo records.
- Automated collection from approved real-world sources is not implemented.
- Live website/feed checking and independent source-content verification are not implemented.
- M4 stores and displays freshness metadata; it does not automatically refresh opportunity facts.
- Authentication and multi-user authorization are not implemented.
- Eligibility evaluation supports a limited structured requirement format.
- Application tracking records student progress but does not submit applications externally.
- AI assistance is planned for a future milestone.

Demo opportunity records are fictional and must not be interpreted as verified real-world opportunities.

---

## Documentation

| Document | Description |
|---|---|
| `PRODUCT_SPEC.md` | Product requirements and scope |
| `AGENTS.md` | Development guidelines and project principles |
| `docs/ARCHITECTURE.md` | System architecture |
| `docs/API_SPECIFICATION.md` | API design and endpoints |
| `docs/DATABASE_DESIGN.md` | Database structure |
| `docs/DATA_SOURCE_STRATEGY.md` | Opportunity data collection strategy |
| `docs/SECURITY_AND_PRIVACY.md` | Security and privacy principles |
| `docs/ROADMAP.md` | Milestone planning and progress |
| `docs/M2_STUDENT_PROFILES_ELIGIBILITY.md` | M2 implementation and validation |
| `data/ELIGIBILITY_ENGINE_DESIGN.md` | Eligibility engine design |

---

## Project Goals

The long-term goal is to build a reliable, intelligent, and practical platform that reduces the effort students spend discovering and managing educational and career opportunities.

The project prioritizes:

- Reliable and structured data
- Explainable decision-making
- Maintainable architecture
- Responsible automation
- Student-focused functionality
- Data integrity and privacy
- Incremental and test-driven development

The system will evolve through clearly defined milestones, prioritizing a dependable foundation before introducing advanced AI capabilities.

---

## Author

**Rushika Patel**

Computer Engineering Student

### Repository

[GitHub — AI Life-Admin Navigator](https://github.com/rushikapatel-016/ai-life-admin-navigator)

---

*This project is under active development. M0 and M2 are complete; M1, M3, and M4 are implemented. M4 provides freshness metadata and monitoring, while automated approved-source collection and live verification remain future work.*
