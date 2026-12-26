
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
  <img src="https://img.shields.io/badge/M5-Implemented-success?style=flat-square"/>
</p>

---

## Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and organizing applications.

Students often encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

The platform brings opportunity discovery, transparent eligibility evaluation, application progress tracking, source-freshness metadata, and basic personalized guidance into a structured web application.

The project combines a React frontend, FastAPI REST backend, SQLite persistence, structured student profiles, a deterministic eligibility engine, application tracking, operational freshness monitoring, and a rule-based guidance service.

**Current implementation: M0 Technical Foundation, M1 Opportunity Catalog, M2 Student Profiles and Explainable Eligibility, M3 Application Tracking, M4 Operational Review / Freshness Metadata, and M5 Basic Opportunity Guidance.**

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
- Structured profile information for eligibility evaluation and guidance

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
- Configurable source-check interval, defaulting to 30 days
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

### 7. Basic Opportunity Guidance — M5

The platform provides a basic rule-based guidance service to help students understand opportunity information and identify useful next steps.

- Opportunity-specific guidance using structured student profile information
- Identification of missing profile information relevant to guidance
- Suggestions to review opportunity deadlines
- Reminders to review eligibility criteria
- Guidance based on opportunity verification status
- Explicit disclosure when an opportunity contains fictional demo data
- Structured guidance response with context and suggestions
- Guidance disclaimer explaining its limitations
- React frontend integration through an interactive guidance panel
- Dedicated API endpoint for retrieving guidance
- Automated tests for guidance generation, missing records, and API behavior

**M5 currently provides rule-based guidance. It does not connect to an external LLM or AI provider.**

Guidance is informational and does not determine, guarantee, or override eligibility results. The deterministic eligibility engine remains responsible for eligibility evaluation.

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

The application follows a modular monolithic architecture with separate API routes, business logic, data models, and database repositories.

This keeps the MVP maintainable while providing a foundation for future expansion.

---

## System Architecture

```mermaid
flowchart TD
    A["🎓 STUDENT"] --> B["React Frontend<br/>Vite Application"]

    B --> C["FastAPI REST Backend"]

    C --> D["Opportunity Catalog"]
    C --> E["Student Profile Service"]
    C --> F["Deterministic Eligibility Engine"]
    C --> G["Application Tracking Service"]
    C --> H["Source Freshness Service"]
    C --> I["Basic Guidance Service"]

    D --> J[("SQLite Database")]
    E --> J
    F --> J
    G --> J
    H --> J
    I --> J

    D --> K["Discover Opportunities"]
    E --> L["Profile Completeness"]
    F --> M["Explainable Eligibility Results"]
    G --> N["Application Progress Dashboard"]
    H --> O["Source Monitoring"]
    I --> P["Guidance and Suggested Next Steps"]

    K --> B
    L --> B
    M --> B
    N --> B
    O --> B
    P --> B

    Q["Future: Approved External Sources"] -.-> D
    R["Future: Optional LLM Provider"] -.-> I

    style A fill:#6C63FF,color:#fff,stroke:#5147D9
    style B fill:#DDEBFF,color:#172B4D,stroke:#5B9BD5
    style C fill:#D5F5E3,color:#145A32,stroke:#28A745
    style J fill:#FFF0CC,color:#704900,stroke:#E0A82E
    style F fill:#E8DDFB,color:#4B267A,stroke:#8E62C9
    style I fill:#FCE4EC,color:#880E4F,stroke:#C65D8B
    style Q fill:#F2F2F2,color:#555,stroke:#999
    style R fill:#F2F2F2,color:#555,stroke:#999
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
|   |   |-- test_ai_guidance.py
|   |
|   |-- database.py
|   |-- init_database.py
|   |-- main.py
|   |-- pytest.ini
|   |-- requirements.txt
|   |
|   |-- opportunity_models.py
|   |-- opportunity_repository.py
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
|   |
|   |-- ai_guidance_service.py
|   |-- ai_guidance_routes.py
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

### Basic AI Guidance

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/ai-guidance/{profile_id}/{opportunity_id}` | Retrieve basic rule-based opportunity guidance |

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

Backend automated tests use Pytest.

Run the complete test suite from the project root:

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
- Guidance generation and grounded suggestion behavior
- Missing profile information identification
- Missing profile and opportunity handling
- Guidance API response and 404 behavior

### Latest Recorded Validation — M5

| Validation | Result |
|---|---|
| Full backend automated test suite | 49 passed |
| M5 guidance tests | 8 passed |
| Frontend production build | Successful |
| Dashboard rendering | Verified |
| Opportunity discovery UI | Verified |
| Student profile UI | Verified |
| Application tracking UI | Verified |
| Source Monitoring UI | Verified |
| Basic Guidance UI | Verified |
| Backend connection | Verified |
| Freshness API via Swagger | HTTP 200 verified |
| Guidance API via Swagger | HTTP 200 verified |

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
| M5 | Basic Rule-Based Opportunity Guidance | Implemented |

### M4 — Implemented Scope

- Added freshness metadata fields to opportunity records
- Added service functions to record check attempts, successes, and failures
- Added freshness-state evaluation
- Added API endpoint for opportunity freshness
- Added Source Monitoring frontend page
- Added automated tests for freshness behavior
- Preserved previous successful verification time when a check fails

### M4 — Remaining Scope

- Research and approve external opportunity data sources
- Implement source-specific retrieval and collection workflows
- Perform actual website or feed checks
- Validate source content and preserve verification evidence
- Schedule collection and freshness checks
- Monitor collection outcomes and data quality
- Review uncertain or changed records

### M5 — Implemented Scope

- Added a basic rule-based guidance service
- Added structured guidance context from student profile and opportunity data
- Identified missing profile information relevant to guidance
- Generated grounded preparation and deadline suggestions
- Added verification and demo-data reminders
- Added a guidance API endpoint
- Integrated guidance into the React frontend
- Added automated guidance service and route tests
- Kept guidance separate from deterministic eligibility evaluation

### Future Development

- Research and integrate approved real-world opportunity sources
- Implement automated collection and content verification
- Expand eligibility criteria support
- Improve profile personalization and readiness analysis
- Evaluate guidance quality using structured test cases
- Explore optional LLM integration with privacy safeguards
- Add authentication and multi-user authorization
- Improve deployment, monitoring, and operational reliability

Any future AI provider integration will remain separate from deterministic eligibility evaluation and will not override eligibility engine outcomes.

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
- M5 provides basic rule-based guidance, not external LLM-generated responses.
- Guidance is informational and does not determine or guarantee eligibility.
- Guidance must not be interpreted as a substitute for official opportunity requirements.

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
- Transparent limitations and uncertainty

The system will evolve through clearly defined milestones, prioritizing a dependable foundation before introducing advanced AI capabilities.

---

## Author

**Rushika Patel**

Computer Engineering Student

### Repository

[GitHub — AI Life-Admin Navigator](https://github.com/rushikapatel-016/ai-life-admin-navigator)

---

*This project is under active development. M0 and M2 are complete; M1, M3, M4, and M5 are implemented. M4 provides freshness metadata and monitoring, while automated approved-source collection and live verification remain future work. M5 provides basic rule-based guidance; external LLM integration remains a future possibility.*
