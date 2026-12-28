
# AI Life-Admin Navigator

## Student Opportunity Intelligence Platform

**Discover opportunities. Understand eligibility. Navigate your future.**

![Project](https://img.shields.io/badge/Project-Portfolio%20MVP-6C63FF?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Frontend](https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Database](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Testing](https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

**Milestones M0–M7 implemented.**

---

## Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to help students discover educational and career opportunities, understand eligibility requirements, organize applications, and identify practical next steps.

Students often face fragmented opportunity information, complicated eligibility criteria, missing profile details, and application deadlines. This platform brings opportunity discovery, transparent eligibility evaluation, application tracking, source-freshness metadata, rule-based guidance, local data collection, and personalized recommendations into a structured web application.

The project is built with a React frontend, Python FastAPI REST backend, SQLite persistence, Pydantic validation, a deterministic eligibility engine, modular business services, and automated tests.

## Key Features

### 1. Opportunity Catalog — M1

- Structured opportunity records for scholarships, internships, grants, competitions, and educational programs
- Opportunity search by keyword
- Category-based filtering
- Opportunity details including provider, description, deadline, location, funding, and eligibility criteria
- SQLite persistence and Pydantic validation
- Opportunity retrieval by ID
- React frontend integration
- Clearly identified fictional demo opportunity records

### 2. Student Profile Management — M2

- Create, retrieve, and update student profiles
- Education level and degree information
- Field of study and institution details
- Current academic year and graduation year
- Academic score and score type
- Structured student information for eligibility evaluation and personalized guidance

### 3. Profile Completeness Analysis — M2

- Evaluate required profile fields
- Identify missing information
- Show completed and required field counts
- Calculate profile completeness percentage
- Display complete or incomplete profile status

### 4. Explainable Eligibility Engine — M2

A deterministic rule-based engine evaluates student information against structured opportunity requirements.

- Requirement-level evaluation results
- Equality, minimum, and maximum comparisons
- Academic field matching
- Missing student information detection
- Unsupported requirement identification
- Explicit unknown requirement handling
- Transparent eligibility explanations
- Structured API responses

#### Eligibility Outcomes

| Status | Meaning |
|---|---|
| Eligible | All evaluated mandatory requirements are satisfied |
| Ineligible | At least one known mandatory requirement is not satisfied |
| Needs Information | Required student information is missing |
| Uncertain | Requirements cannot be reliably evaluated |

The system does not assume that unknown mandatory requirements are satisfied.

### 5. Application Tracking — M3

- Save opportunities to an application tracker
- Associate application records with student profiles
- Retrieve tracked applications
- Prevent duplicate tracking of the same opportunity by a student
- Update application status and notes
- Remove tracked applications
- Record submission timestamps when an application is marked Submitted
- Display application records and progress in the frontend
- Display tracked application counts on the dashboard

#### Supported Application Statuses

| Status | Purpose |
|---|---|
| Saved | Opportunity saved for consideration |
| Preparing | Student is preparing an application |
| Ready to Apply | Preparation is complete |
| Submitted | Student has submitted the application externally |
| Accepted | Application accepted |
| Rejected | Application rejected |
| Withdrawn | Student withdrew the application |

Application tracking organizes student-managed progress. It does not submit applications to external portals.

### 6. Source Freshness and Operational Monitoring — M4

- Freshness metadata stored with opportunity records
- Configurable source-check interval, defaulting to 30 days
- Last check attempt timestamp
- Last successful verification timestamp
- Source-check status and recorded error
- Fresh, stale, never-verified, and demo freshness states
- API endpoint to retrieve opportunity freshness information
- Source Monitoring frontend page with catalog-level freshness counts and record details
- Demo opportunities excluded from source-check recording operations
- Failed checks preserve the previous successful verification timestamp
- Clear disclosure that freshness metadata is not live website verification

**Implemented scope:** The application tracks freshness metadata and presents operational status. It does not automatically visit source websites or independently verify their content.

### 7. Basic Opportunity Guidance — M5

A rule-based guidance service helps students understand opportunity information and identify useful next steps.

- Opportunity-specific guidance using student profile and opportunity information
- Identification of missing profile information relevant to guidance
- Suggestions to review opportunity deadlines
- Reminders to review eligibility criteria
- Guidance based on opportunity verification status
- Explicit disclosure when an opportunity contains fictional demo data
- Structured guidance responses with context and suggestions
- Guidance disclaimer explaining limitations
- React frontend integration through an interactive guidance panel
- Dedicated API endpoint
- Automated tests for guidance generation and API behavior

**Implemented scope:** M5 provides rule-based guidance. It does not connect to an external LLM or AI provider. Guidance does not determine, guarantee, or override eligibility results.

### 8. Local Opportunity Collection Pipeline — M6

The platform includes a controlled pipeline for accepting and processing locally supplied opportunity data.

- Registered local source management
- Source registry and source metadata
- Local payload intake
- Opportunity record validation
- Duplicate detection against existing catalog records and within submitted batches
- Accepted, rejected, and duplicate record counts
- Validation errors and processing summaries
- Collection API endpoints
- Automated tests for pipeline behavior

**Implemented scope:** The pipeline processes local curated or sample data. Automated collection from third-party websites, portals, or feeds is not implemented.

### 9. Personalized Recommendations and Readiness — M7

The recommendation service provides explainable, profile-based opportunity recommendations.

- Generate recommendations for a student profile
- Evaluate eligibility using the existing deterministic eligibility engine
- Calculate rule-based match scores
- Rank opportunities using recommendation scores and eligibility information
- Provide explanations for recommendation results
- Display eligibility status and profile completeness
- Identify missing profile information and opportunity requirements
- Suggest practical readiness actions
- Display deadline and verification information where available
- Clearly label fictional demo records
- Provide recommendation API endpoint
- Integrate personalized recommendation cards into the React dashboard
- Support saving recommended opportunities to the application tracker
- Automated service and route tests

**Important:** Recommendation scores indicate a rule-based match, not a guarantee of eligibility, selection, funding, or acceptance. Eligibility remains the responsibility of the deterministic eligibility engine.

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

## System Architecture

```mermaid
flowchart TD
    A["Student"] --> B["React Frontend<br/>Vite Application"]
    B --> C["FastAPI REST Backend"]

    C --> D["Opportunity Catalog"]
    C --> E["Student Profile Service"]
    C --> F["Eligibility Engine"]
    C --> G["Application Tracking"]
    C --> H["Source Freshness Service"]
    C --> I["Rule-Based Guidance"]
    C --> J["Local Collection Pipeline"]
    C --> K["Recommendation Service"]

    D --> L[("SQLite Database")]
    E --> L
    F --> L
    G --> L
    H --> L
    I --> L
    J --> L
    K --> L

    D --> M["Opportunity Discovery"]
    E --> N["Profile Completeness"]
    F --> O["Explainable Eligibility"]
    G --> P["Application Progress"]
    H --> Q["Source Monitoring"]
    I --> R["Guidance and Next Steps"]
    J --> S["Validated Local Data"]
    K --> T["Personalized Recommendations"]

    M --> B
    N --> B
    O --> B
    P --> B
    Q --> B
    R --> B
    S --> B
    T --> B

    U["Future: Approved External Data Sources"] -.-> J
    V["Future: Optional LLM Provider"] -.-> I
```

The application follows a modular monolithic architecture, with separate API routes, business logic, models, and repositories. This keeps the MVP manageable and maintainable while allowing future enhancements.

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

### Basic Guidance

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/ai-guidance/{profile_id}/{opportunity_id}` | Retrieve rule-based opportunity guidance |

### Local Collection and Source Registry

The M6 collection and source registry routes are implemented in the backend. Exact request schemas and route details are available in the source code and FastAPI Swagger UI.

### Personalized Recommendations

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/recommendations/{profile_id}` | Retrieve personalized opportunity recommendations for a student profile |

Interactive API documentation is available at `/docs` when the backend is running.

## Project Structure

```text
ai-life-admin-navigator/
├── backend/
│   ├── tests/
│   │   ├── conftest.py
│   │   ├── test_health.py
│   │   ├── test_opportunities.py
│   │   ├── test_student_profiles.py
│   │   ├── test_application_routes.py
│   │   ├── test_source_freshness.py
│   │   ├── test_ai_guidance.py
│   │   ├── test_collection_pipeline.py
│   │   ├── test_recommendation_routes.py
│   │   └── test_recommendation_service.py
│   ├── database.py
│   ├── init_database.py
│   ├── main.py
│   ├── requirements.txt
│   ├── opportunity_models.py
│   ├── opportunity_repository.py
│   ├── student_models.py
│   ├── student_repository.py
│   ├── student_routes.py
│   ├── profile_service.py
│   ├── eligibility_engine.py
│   ├── eligibility_routes.py
│   ├── field_matching.py
│   ├── application_models.py
│   ├── application_repository.py
│   ├── application_service.py
│   ├── application_routes.py
│   ├── source_freshness_service.py
│   ├── ai_guidance_service.py
│   ├── ai_guidance_routes.py
│   ├── collection_models.py
│   ├── collection_validation_service.py
│   ├── collection_deduplication_service.py
│   ├── collection_repository.py
│   ├── collection_service.py
│   ├── collection_routes.py
│   ├── source_registry.py
│   ├── source_registry_routes.py
│   ├── recommendation_service.py
│   └── recommendation_routes.py
├── data/
│   ├── ELIGIBILITY_ENGINE_DESIGN.md
│   └── opportunities.json
├── docs/
│   ├── API_SPECIFICATION.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE_DESIGN.md
│   ├── DATA_SOURCE_STRATEGY.md
│   ├── ROADMAP.md
│   ├── SECURITY_AND_PRIVACY.md
│   └── source-reviews/
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── api.js
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── .gitignore
├── AGENTS.md
├── PRODUCT_SPEC.md
└── README.md
```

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

### 2. Setup the Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python init_database.py
uvicorn main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

Swagger API Documentation: `http://127.0.0.1:8000/docs`

Health Endpoint: `http://127.0.0.1:8000/health`

Keep the backend terminal running.

### 3. Setup the Frontend

Open a second terminal from the project root:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

Keep the frontend terminal running and open the displayed local URL in your browser.

## Testing and Validation

The backend automated tests use Pytest.

Run the complete test suite from the repository root:

```powershell
python -m pytest
```

Build the frontend for production:

```powershell
npm run build --prefix .\frontend
```

Check Git changes for whitespace errors:

```powershell
git diff --check
```

### Latest Recorded Validation — M7

| Validation | Result |
|---|---|
| Full backend automated test suite | 79 passed |
| Frontend production build | Successful |
| Git diff whitespace check | Clean |
| Dashboard and recommendation panel | Manually verified |
| Backend connection | Verified |
| Personalized recommendation API | Tested |
| M7 commit | `ea8b9ea` |
| M7 push to GitHub | Successful |

One non-blocking Starlette deprecation warning was observed during backend testing. It did not cause test failures.

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Technical Foundation | Complete |
| M1 | Opportunity Catalog | Implemented |
| M2 | Student Profiles and Explainable Eligibility | Complete |
| M3 | Application Tracking | Implemented |
| M4 | Operational Review and Source Freshness Metadata | Implemented |
| M5 | Basic Rule-Based Opportunity Guidance | Implemented |
| M6 | Local Opportunity Collection Pipeline | Complete |
| M7 | Student Readiness and Personalized Recommendations | Complete |

## Current Limitations

This project is a portfolio MVP built around local curated and sample opportunity data.

- The current opportunity catalog contains demo or sample records; demo records are fictional and are not verified real-world listings.
- Automated collection from third-party portals, websites, or feeds is not implemented.
- Live website checking and independent source-content verification are not implemented.
- Source freshness functionality tracks metadata and recorded operational status; it does not automatically refresh opportunity facts.
- Authentication and multi-user authorization are not implemented.
- Eligibility evaluation supports a limited structured requirement format; unsupported or unknown criteria are not assumed satisfied.
- The collection pipeline currently processes local data and does not scrape external websites.
- Application tracking records student progress but does not submit applications externally.
- M5 guidance is rule-based and does not connect to an external LLM provider.
- M7 recommendation scores are explainable rule-based matches, not predictions of award, selection, or acceptance.
- Guidance and recommendations are informational and must not be treated as official eligibility decisions.
- Students should confirm final requirements and deadlines with the official opportunity provider.

## Future Development

Possible future improvements include:

- Add authentication and multi-user authorization
- Improve support for additional eligibility requirement types
- Expand curated real-world opportunity records with source references and review evidence
- Integrate approved external data sources when feasible
- Add scheduled collection and source verification workflows
- Improve recommendation quality and evaluation
- Explore optional LLM-based assistance with privacy safeguards and grounded responses
- Improve deployment, monitoring, and operational reliability
- Add more comprehensive frontend tests and accessibility improvements

External source integrations and external LLM capabilities are future possibilities, not part of the current implementation.

## Engineering Principles

The project prioritizes:

- Reliable and structured data
- Explainable decision-making
- Maintainable architecture
- Responsible automation
- Student-focused functionality
- Data integrity and privacy
- Incremental, test-driven development
- Transparent limitations and uncertainty

## Author

**Rushika Patel**  
Computer Engineering Student

### Repository

[GitHub — AI Life-Admin Navigator](https://github.com/rushikapatel-016/ai-life-admin-navigator)

---

*AI Life-Admin Navigator is an evolving student opportunity intelligence portfolio project. Milestones M0–M7 are implemented. The current MVP uses local data, explainable eligibility rules, application tracking, freshness metadata, rule-based guidance, and personalized recommendations. Automated external data collection, live source verification, authentication, and external LLM integration remain future enhancements.*
