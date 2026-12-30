# AI Life-Admin Navigator

### Student Opportunity Intelligence Platform

**Discover opportunities. Understand eligibility. Navigate your future.**

<p align="center">
  <img src="https://img.shields.io/badge/Project-Portfolio%20MVP-6C63FF?style=for-the-badge" alt="Portfolio MVP"/>
  <img src="https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react" alt="React"/>
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=for-the-badge&logo=pytest" alt="Pytest"/>
  <img src="https://img.shields.io/badge/Frontend%20Deployment-Vercel-black?style=for-the-badge&logo=vercel" alt="Vercel"/>
  <img src="https://img.shields.io/badge/Backend%20Deployment-Render-46E3B7?style=for-the-badge&logo=render" alt="Render"/>
</p>

---

## Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and organizing applications.

Students often encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

The platform brings opportunity discovery, transparent eligibility evaluation, application progress tracking, source-freshness metadata, and personalized guidance into a structured web application.

The project combines a React frontend, FastAPI REST backend, SQLite database, structured student profiles, a deterministic eligibility engine, application tracking, operational freshness monitoring, a rule-based guidance service, local opportunity collection and validation, and explainable personalized recommendations.

### Current Implementation

- M0 — Technical Foundation
- M1 — Opportunity Catalog
- M2 — Student Profiles and Explainable Eligibility
- M3 — Application Tracking
- M4 — Operational Review and Freshness Metadata
- M5 — Basic Opportunity Guidance
- M6 — Local Opportunity Collection Pipeline
- M7 — Student Readiness and Personalized Recommendations
- M8 — Final UI Polish and User Experience
- M11 — Free Development Deployment

**Project status: M0–M8 implemented. M11 deployed in a free development environment.**

The application uses curated and sample opportunity data. The frontend and backend are deployed and communicating successfully. The current deployment is intended for development, demonstration, and portfolio presentation.

External integrations, authentication, durable cloud database storage, and production-grade operational readiness remain future extensions.

---

## Key Features

### 1. Opportunity Catalog — M1

- Structured opportunity records
- Scholarships, internships, grants, competitions, and educational programs
- Keyword-based search
- Category-based filtering
- Opportunity details including provider, description, deadline, location, funding, and eligibility criteria
- SQLite database storage and Pydantic validation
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

Application Tracking does not submit applications to external websites. It records and organizes student-managed application progress.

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

M4 currently tracks freshness metadata and presents operational status. It does not automatically visit source websites, collect listings, or independently verify their content.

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

M5 currently provides rule-based guidance. It does not connect to an external LLM or AI provider.

### 8. Local Opportunity Collection Pipeline — M6

M6 provides a controlled pipeline for importing opportunity records from local payloads without automatically collecting data from third-party websites.

- Registered local source validation
- Payload and opportunity record validation
- Basic duplicate detection against the catalog and within an incoming batch
- Accepted, rejected, and duplicate record counts
- Structured validation errors and import summary
- Source registry and source review documentation
- Collection API endpoints and automated tests

M6 is a local-data pipeline only. External portal access, scraping, scheduled website collection, and automated third-party integrations are not implemented.

### 9. Student Readiness and Personalized Recommendations — M7

M7 ranks catalog opportunities for a student using explainable rules and existing profile and eligibility information.

- Personalized recommendations endpoint for a student profile
- Rule-based match score with a maximum of 100
- Match explanations describing the factors contributing to the score
- Eligibility outcome and requirement-level details included with each recommendation
- Profile completeness included in recommendation results
- Readiness suggestions for missing information, uncertain criteria, documents, and deadlines
- Demo-data and verification-status disclosures
- Recommendations sorted by match score
- Dashboard recommendation cards
- Option to save a recommendation to the application tracker
- Automated service and route tests

Match scores represent relevance, not acceptance probability. Eligibility remains separately evaluated by the deterministic eligibility engine.

Opportunities without structured requirements are marked Uncertain rather than assumed eligible.

Guidance is informational and does not determine, guarantee, or override eligibility results. The deterministic eligibility engine remains responsible for eligibility evaluation.

### 10. Final UI Polish and User Experience — M8

M8 focuses on improving the usability, responsiveness, and operational behavior of the existing application without expanding the MVP scope.

- Final frontend layout and visual polish
- Responsive UI review across mobile, tablet, laptop, and desktop sizes
- Dashboard and navigation page verification
- Opportunity discovery and filtering verification
- Profile and eligibility page review
- Application tracker CRUD and status persistence verification
- Recommendation cards and save-to-tracker workflow verification
- Source Monitoring and guidance UI review
- Helpful empty states for filters without matching records
- Backend connection status and disconnected-state handling
- Graceful behavior when the backend is unavailable
- Recovery verification after restarting the backend
- Frontend production build validation

M8 completes the main MVP implementation and user-experience review. Deployment is documented under M11. External integrations and production-grade deployment remain future improvements.

### 11. Deployment and Production Readiness — M11

The frontend and backend have been deployed to free development hosting services.

#### Deployment Configuration

- React frontend deployed using Vercel
- FastAPI backend deployed using Render
- Frontend-to-backend API connectivity configured
- Backend health endpoint verified
- SQLite database and demo records initialized during backend startup
- Deployed opportunity catalog endpoint verified
- Deployed student profile endpoint verified
- Deployed recommendation endpoint verified
- Deployed application tracker endpoint verified
- Dashboard successfully loads data from the deployed backend
- Deployment logs reviewed for successful startup and API responses

#### Database Persistence Limitation

- The deployed backend currently uses SQLite on Render's free service filesystem.
- Persistent disk storage requires a paid Render plan and has not been configured.
- SQLite data may be lost when the service restarts, redeploys, or its temporary filesystem is reset.
- Demo records are initialized during application startup.
- Reliable persistence of user-created application tracking data across restarts is not guaranteed.

#### Deployment Scope

The current deployment is intended for development, demonstration, and portfolio presentation.

It is not a production-ready multi-user service. Authentication, authorization, durable cloud database storage, and production-grade operational reliability remain future improvements.

M11 deployment is complete for the current free development environment, with persistent database storage documented as a known limitation.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Frontend Build Tool | Vite |
| Frontend Hosting | Vercel |
| Backend Language | Python |
| Backend Framework | FastAPI |
| Backend Hosting | Render |
| API Architecture | REST |
| Database | SQLite |
| Data Validation | Pydantic |
| Testing Framework | Pytest |
| Version Control | Git |
| Repository Hosting | GitHub |

## Engineering Approach

The application follows a modular monolithic architecture with separate API routes, business logic, data models, and database repositories.

This keeps the MVP maintainable while providing a foundation for future expansion.

---

## 🏛️ System Architecture

<div align="center">

### AI Life-Admin Navigator

*An intelligent, modular platform for student opportunity discovery and guidance.*

</div>

```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "background": "#FFFFFF",
    "primaryColor": "#EAF5FF",
    "primaryTextColor": "#183B56",
    "primaryBorderColor": "#91C9F7",
    "lineColor": "#8ABDE8",
    "secondaryColor": "#F5FAFF",
    "tertiaryColor": "#FFFFFF",
    "clusterBkg": "#F5FAFF",
    "clusterBorder": "#B7DDFB",
    "fontFamily": "Inter, Segoe UI, sans-serif"
  },
  "flowchart": {
    "curve": "basis",
    "nodeSpacing": 35,
    "rankSpacing": 50,
    "padding": 18,
    "htmlLabels": true
  }
}}%%

flowchart TB

    STUDENT(["🎓 STUDENT<br/>Opportunity Seeker"])

    subgraph PRESENTATION["01 · PRESENTATION LAYER"]
        direction TB
        FRONTEND["React + Vite<br/><b>Student Web Interface</b>"]

        subgraph UI_MODULES["STUDENT EXPERIENCE"]
            direction LR
            DISCOVER["Opportunity<br/>Discovery"]
            PROFILE_UI["Student<br/>Profile"]
            ELIGIBILITY_UI["Eligibility<br/>Analysis"]
            APPLICATION_UI["Application<br/>Tracker"]
            DASHBOARD["Dashboard &<br/>Guidance"]
        end

        FRONTEND --> UI_MODULES
    end

    subgraph APPLICATION["02 · APPLICATION LAYER"]
        direction TB
        API["FastAPI<br/><b>REST API & Request Handling</b>"]

        subgraph CORE["CORE BUSINESS SERVICES"]
            direction LR
            CATALOG["Opportunity<br/>Catalog"]
            STUDENT_PROFILE["Profile<br/>Management"]
            ELIGIBILITY["Deterministic<br/>Eligibility Engine"]
            TRACKER["Application<br/>Tracking"]
        end

        subgraph INTELLIGENCE["STUDENT INTELLIGENCE SERVICES"]
            direction LR
            RECOMMEND["Explainable<br/>Recommendations"]
            GUIDANCE["Rule-Based<br/>Guidance"]
            FRESHNESS["Source Freshness<br/>Metadata"]
        end

        subgraph COLLECTION["LOCAL DATA COLLECTION PIPELINE"]
            direction LR
            REGISTRY["Source<br/>Registry"]
            VALIDATION["Record<br/>Validation"]
            DEDUP["Duplicate<br/>Detection"]
        end

        API --> CORE
        API --> INTELLIGENCE
        API --> COLLECTION
    end

    DATABASE[("SQLite<br/><b>Application Data Storage</b>")]

    STUDENT --> FRONTEND
    UI_MODULES <-->|HTTP / JSON| API

    CATALOG <--> DATABASE
    STUDENT_PROFILE <--> DATABASE
    TRACKER <--> DATABASE

    INTELLIGENCE --> CORE
    COLLECTION --> CATALOG
    COLLECTION <--> DATABASE

    subgraph FUTURE["03 · FUTURE EXTENSIONS · NOT IMPLEMENTED"]
        direction LR
        EXTERNAL["Approved External<br/>Data Integrations"]
        LLM["Optional LLM<br/>Assistance"]
        CLOUD["Authentication &<br/>Production Infrastructure"]
    end

    API -.-> FUTURE

    classDef student fill:#FFFFFF,stroke:#8ABDE8,color:#183B56,stroke-width:2px
    classDef frontend fill:#EAF5FF,stroke:#91C9F7,color:#183B56,stroke-width:2px
    classDef ui fill:#FFFFFF,stroke:#B7DDFB,color:#244C6A,stroke-width:1px
    classDef api fill:#DCEEFF,stroke:#76B4E6,color:#183B56,stroke-width:2px
    classDef core fill:#FFFFFF,stroke:#A7D3F5,color:#244C6A,stroke-width:1.5px
    classDef intelligence fill:#EFF8FF,stroke:#91C9F7,color:#244C6A,stroke-width:1.5px
    classDef collection fill:#F8FCFF,stroke:#B7DDFB,color:#244C6A,stroke-width:1.5px
    classDef database fill:#E4F2FF,stroke:#76B4E6,color:#183B56,stroke-width:2.5px
    classDef future fill:#FFFFFF,stroke:#B9CFE0,color:#70869A,stroke-width:1px,stroke-dasharray:5 5

    class STUDENT student
    class FRONTEND frontend
    class DISCOVER,PROFILE_UI,ELIGIBILITY_UI,APPLICATION_UI,DASHBOARD ui
    class API api
    class CATALOG,STUDENT_PROFILE,ELIGIBILITY,TRACKER core
    class RECOMMEND,GUIDANCE,FRESHNESS intelligence
    class REGISTRY,VALIDATION,DEDUP collection
    class DATABASE database
    class EXTERNAL,LLM,CLOUD future

    style PRESENTATION fill:#F5FAFF,stroke:#A7D3F5,stroke-width:2px
    style APPLICATION fill:#FFFFFF,stroke:#91C9F7,stroke-width:2px
    style CORE fill:#F8FCFF,stroke:#C0DFF6,stroke-width:1.5px
    style INTELLIGENCE fill:#EFF8FF,stroke:#A7D3F5,stroke-width:1.5px
    style COLLECTION fill:#FFFFFF,stroke:#C0DFF6,stroke-width:1.5px
    style FUTURE fill:#FFFFFF,stroke:#B9CFE0,stroke-width:1.5px,stroke-dasharray:5 5
```

<div align="center">

**CLEAN ARCHITECTURE · EXPLAINABLE INTELLIGENCE · LOCAL-FIRST DESIGN**

</div>

### Architecture Summary

| Layer | Responsibility |
|---|---|
| Student | Explore opportunities, manage profile, track applications |
| React + Vite | Interactive dashboard and frontend experience |
| FastAPI | REST API and communication between frontend and backend |
| Core Services | Profiles, opportunity catalog, eligibility evaluation, application tracking |
| Intelligence Services | Rule-based guidance, personalized recommendations, source freshness monitoring |
| Collection Pipeline | Local data collection, validation, duplicate detection |
| SQLite | Storage for application data |
| Vercel | Frontend development deployment |
| Render | Backend development deployment |
| Future Extensions | Approved external data integrations, optional LLM assistance, authentication, and production infrastructure |

### Key Design Principles

- **Modular Architecture:** Each service has a focused responsibility.
- **Explainable Decisions:** Eligibility results are supported by criteria and explanations.
- **Data Quality:** Opportunity data is validated and checked for duplicates.
- **Student-Centric Intelligence:** Recommendations and guidance are generated using profile and opportunity information.
- **Responsible AI:** AI assistance is optional and cannot guarantee eligibility or override deterministic rules.
- **Transparent Limitations:** The current system uses local curated/sample data. External integrations and LLM assistance are future extensions.

---

## Project Structure

```text
ai-life-admin-navigator/
├── backend/
│   ├── tests/
│   │   ├── test_health.py
│   │   ├── test_opportunities.py
│   │   ├── test_student_profiles.py
│   │   ├── test_application_routes.py
│   │   ├── test_source_freshness.py
│   │   ├── test_ai_guidance.py
│   │   ├── test_collection_pipeline.py
│   │   ├── test_recommendation_service.py
│   │   └── test_recommendation_routes.py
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
│   ├── SECURITY_AND_PRIVACY.md
│   ├── ROADMAP.md
│   ├── M2_STUDENT_PROFILES_ELIGIBILITY.md
│   ├── COLLECTION_PIPELINE_DESIGN.md
│   ├── M6_COLLECTION_PIPELINE_DESIGN.md
│   ├── SOURCE_REVIEW_REGISTER.md
│   └── Project_Screenshots.pdf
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

### Basic Opportunity Guidance

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/ai-guidance/{profile_id}/{opportunity_id}` | Retrieve basic rule-based opportunity guidance |

### Local Collection Pipeline — M6

| Method | Endpoint | Purpose |
|---|---|---|
| Collection routes | `/collection/` | Validate and process local opportunity payloads |
| Source registry routes | `/source-registry/` | Retrieve and manage registered source metadata |

See the FastAPI Swagger UI for the exact collection and source registry operations.

### Personalized Recommendations — M7

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/recommendations/{profile_id}` | Retrieve explainable, ranked recommendations for a student profile |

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

## Deployment

### Development Deployment

| Component | Platform | Deployment Status |
|---|---|---|
| React Frontend | Vercel | Deployed |
| FastAPI Backend | Render | Deployed |
| API Connectivity | Frontend to Backend | Verified |
| SQLite Database | Render Free Filesystem | Initialized; persistence not guaranteed |

The deployed frontend communicates with the deployed backend and successfully retrieves dashboard information.

### Deployment Limitations

- The application uses free development hosting.
- Render's free filesystem does not provide guaranteed durable SQLite storage.
- Database contents may be lost during service restarts, redeployments, or filesystem resets.
- Demo records are initialized during backend startup.
- Saved user application tracking records are not guaranteed to persist across restarts.
- Authentication and multi-user authorization are not implemented.
- The deployment is not intended for production use with real student data.

Persistent database storage and production-grade deployment remain future improvements.

---

## Testing and Validation

Backend automated tests use Pytest.

Run the complete test suite from the project root:

```powershell
python -m pytest
```

### Test Coverage

- Backend health and database connection
- Opportunity API listing and retrieval
- Opportunity search and category filtering
- Empty catalog behavior
- Student profile creation, retrieval, and updating
- Duplicate profile rejection
- Profile completeness calculation
- Eligibility evaluation and requirement handling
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
- Local collection payload validation
- Unknown source rejection
- Duplicate opportunity detection
- Accepted and rejected collection records
- Recommendation score and explanation generation
- Eligibility-aware recommendation behavior
- Profile readiness suggestions
- Recommendation API route behavior

### Latest Recorded Backend Validation — M7

| Validation | Result |
|---|---|
| Backend automated test suite | 79 passed |
| Backend warning | 1 non-blocking Starlette deprecation warning |

The 79-test result is the latest recorded backend suite from M7. It is not claimed as a newly rerun test suite during deployment.

### M8 Frontend and User Experience Validation

| Validation | Result |
|---|---|
| Frontend production build | Successful |
| Dashboard and navigation pages | Manually verified |
| Opportunity discovery and filtering | Manually verified |
| Profile and eligibility pages | Manually verified |
| Application tracker CRUD | Manually verified |
| Application status persistence after refresh | Verified locally |
| Personalized recommendation cards | Manually verified |
| Recommendation save-to-tracker workflow | Manually verified |
| Source Monitoring UI | Verified |
| Opportunity guidance UI | Verified |
| Backend connection status | Verified |
| Backend disconnected-state handling | Verified |
| Frontend recovery after backend restart | Verified |
| Empty-filter state | Verified |
| Responsive layout at 320 × 700 | Reviewed |
| Responsive layout at 390 × 844 | Reviewed |
| Responsive layout at 768 × 1024 | Reviewed |
| Responsive layout at 1366 × 768 | Reviewed |
| Responsive layout at 1440 × 900 | Reviewed |

### M11 Deployed Environment Validation

| Validation | Result |
|---|---|
| Render backend startup | Successful |
| Database initialization | Successful |
| Demo opportunity records initialized | Successful |
| Demo student profile initialized | Successful |
| Backend health endpoint | HTTP 200 |
| Opportunity catalog endpoint | HTTP 200 |
| Student profile endpoint | HTTP 200 |
| Profile completeness endpoint | HTTP 200 |
| Recommendation endpoint | HTTP 200 |
| Application tracker endpoint | HTTP 200 |
| Frontend backend connection | Successful |
| Dashboard data loading | Verified |
| Persistent database storage | Not configured on free plan |

---

## Development Roadmap

The project follows an incremental development approach, prioritizing a dependable technical foundation, explainable decision-making, and usable student-facing functionality before introducing advanced automation.

### Milestone Overview

| Milestone | Description | Status |
|---|---|---|
| M0 | Technical Foundation | Complete |
| M1 | Opportunity Catalog | Complete |
| M2 | Student Profiles and Explainable Eligibility | Complete |
| M3 | Application Tracking | Complete |
| M4 | Operational Review and Source Freshness Metadata | Complete |
| M5 | Basic Rule-Based Opportunity Guidance | Complete |
| M6 | Local Opportunity Collection Pipeline | Complete |
| M7 | Student Readiness and Personalized Recommendations | Complete |
| M8 | Final UI Polish and User Experience | Complete |
| M9 | Documentation and Portfolio Presentation | In Progress |
| M10 | GitHub Repository Finalization | Planned |
| M11 | Deployment and Production Readiness | Complete — Free Development Deployment |
| M12 | Portfolio Completion and Project Showcase | Planned |

### M0 — Technical Foundation

- Initialized React frontend using Vite
- Initialized Python backend using FastAPI
- Established SQLite configuration
- Created backend health endpoint
- Connected frontend and backend
- Established initial project structure

### M1 — Opportunity Catalog

- Created structured opportunity records
- Added opportunity categories
- Implemented catalog retrieval
- Added keyword search and category filtering
- Added opportunity details
- Connected catalog to React frontend
- Introduced clearly identified demo data

### M2 — Student Profiles and Explainable Eligibility

- Implemented student profile creation and retrieval
- Added profile update functionality
- Created profile completeness analysis
- Added missing-field identification
- Implemented deterministic eligibility evaluation
- Added structured requirement comparisons
- Added transparent eligibility explanations
- Introduced explicit handling of unknown criteria
- Added automated tests for profile and eligibility behavior

### M3 — Application Tracking

- Added application tracking models and repositories
- Implemented application creation and retrieval
- Added duplicate tracking prevention
- Implemented application status updates
- Added notes and submission timestamps
- Added application deletion
- Integrated application tracking into the frontend
- Added automated tests for application lifecycle behavior

### M4 — Operational Review and Source Freshness

- Added freshness metadata fields to opportunity records
- Added service functions to record check attempts, successes, and failures
- Added freshness-state evaluation
- Added API endpoint for opportunity freshness
- Added Source Monitoring frontend page
- Added automated tests for freshness behavior
- Preserved previous successful verification time when a check fails

### M5 — Basic Guidance

- Added a basic rule-based guidance service
- Added structured guidance context from student profile and opportunity data
- Identified missing profile information relevant to guidance
- Generated grounded preparation and deadline suggestions
- Added verification and demo-data reminders
- Added a guidance API endpoint
- Integrated guidance into the React frontend
- Added automated guidance service and route tests
- Kept guidance separate from deterministic eligibility evaluation

### M6 — Local Collection Pipeline

- Added registered local source validation
- Added payload and opportunity record validation
- Added duplicate detection
- Added collection result summaries
- Added source registry metadata
- Added collection API routes
- Added source review documentation
- Added automated pipeline tests

### M7 — Student Readiness and Recommendations

- Added profile-based opportunity recommendations
- Added explainable rule-based matching scores
- Integrated eligibility evaluation into recommendation results
- Added match explanations and readiness suggestions
- Added profile completeness information
- Added demo and verification disclosures
- Added recommendation API routes
- Integrated recommendation cards into the dashboard
- Added save-to-tracker functionality
- Added recommendation service and route tests

### M8 — Final UI Polish and User Experience

- Refined frontend styling and page layouts
- Reviewed the dashboard and navigation pages
- Verified opportunity discovery, filtering, and empty states
- Verified profile and eligibility screens
- Verified application tracker CRUD and status persistence
- Reviewed recommendation cards and tracker integration
- Verified guidance and Source Monitoring UI
- Tested backend disconnected-state handling
- Verified frontend recovery after backend restart
- Reviewed responsive layouts at five viewport sizes
- Completed final frontend production build
- Completed final UI review

### M9 — Documentation and Portfolio Presentation

- Review and finalize the README
- Preserve existing technical documentation
- Add architecture and milestone diagrams
- Update the project roadmap and status
- Review API and setup instructions
- Organize project documentation
- Prepare project screenshots and demo presentation

### M10 — GitHub Repository Finalization

- Review repository file organization
- Verify README and documentation consistency
- Review commit history and project milestones
- Ensure generated files and local environment files are excluded
- Finalize project changes and synchronize the repository
- Prepare the repository for public portfolio review

### M11 — Deployment and Production Readiness

**Status: Deployed — Free Development Environment**

- Deployed React frontend using Vercel
- Deployed FastAPI backend using Render
- Configured frontend and backend deployment
- Reviewed environment configuration
- Initialized SQLite database and demo records on backend startup
- Verified deployed API connectivity
- Reviewed error handling and deployment logs
- Tested deployed application dashboard behavior
- Verified opportunity catalog, student profile, recommendations, and application tracker API responses
- Confirmed frontend successfully displays deployed backend data
- Documented free-tier database persistence limitations

The deployment is complete for development and portfolio demonstration. Durable database storage and production-grade operational reliability remain future improvements.

### M12 — Portfolio Completion and Project Showcase

- Prepare a clear project demonstration
- Add verified application screenshots
- Explain architecture and technical decisions
- Document project scope and limitations
- Finalize the portfolio presentation

---

## Future Development

Potential future improvements include:

- Improve recommendation scoring and readiness guidance using evaluation cases
- Expand supported structured eligibility criteria
- Add optional LLM guidance with privacy safeguards
- Add authentication and multi-user authorization
- Introduce durable cloud database storage
- Improve deployment, monitoring, and operational reliability
- Consider external source integrations only as a separately scoped future feature, subject to source permissions and reliability review

Any future AI provider integration will remain separate from deterministic eligibility evaluation and will not override eligibility engine outcomes.

---

## Current Limitations

The current implementation is an evolving MVP.

- The opportunity catalog currently contains demo records.
- M6 accepts and validates local data; it does not automatically collect from external websites or portals.
- Live website/feed checking and independent source-content verification are not implemented.
- M4 stores and displays freshness metadata; it does not automatically refresh opportunity facts.
- Authentication and multi-user authorization are not implemented.
- Eligibility evaluation supports a limited structured requirement format.
- Application tracking records student progress but does not submit applications externally.
- M5 provides basic rule-based guidance, not external LLM-generated responses.
- M7 uses explainable heuristic matching; its score is not an acceptance probability.
- Opportunities without structured eligibility requirements may receive an Uncertain eligibility result.
- Guidance and recommendations are informational and do not determine or guarantee eligibility.
- Guidance must not be interpreted as a substitute for official opportunity requirements.
- Demo opportunity records are fictional and must not be interpreted as verified real-world opportunities.
- The application is deployed using free development hosting.
- Render's free filesystem does not guarantee durable SQLite storage.
- Database contents and user-created application tracking records may be lost after service restarts or redeployments.
- Production-grade deployment, authentication, authorization, and durable cloud database storage have not been implemented.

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
| `docs/COLLECTION_PIPELINE_DESIGN.md` | M6 local collection pipeline design |
| `docs/M6_COLLECTION_PIPELINE_DESIGN.md` | M6 milestone design |
| `docs/SOURCE_REVIEW_REGISTER.md` | Source review register |
| `docs/Project_Screenshots.pdf` | Consolidated screenshots of the application UI |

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

Built with curiosity, engineering discipline, and a vision for smarter student opportunities.

**Discover better. Prepare smarter. Navigate your future.**

---

## Project Status

**M0–M8 implemented. M11 deployed in a free development environment.**

The platform currently uses curated/sample data. The React frontend is deployed on Vercel and the FastAPI backend on Render, with successful API connectivity and dashboard data loading.

External portal access, automatic third-party website collection, live source verification, authentication, durable cloud database storage, production-grade deployment, and external LLM integration are not implemented.

The deployed application is intended for development, demonstration, and portfolio presentation. Persistent SQLite data on Render's free filesystem is not guaranteed across service restarts or redeployments.
