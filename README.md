
# ✨ AI Life-Admin Navigator

### 🎓 Student Opportunity Intelligence Platform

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
  <img src="https://img.shields.io/badge/M6-Complete-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M7-Implemented-success?style=flat-square"/>
</p>

---

## 🌟 Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and organizing applications.

Students often encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

This platform brings opportunity discovery, transparent eligibility evaluation, application progress tracking, source-freshness metadata, and personalized guidance into a structured web application.

The system combines a React frontend, FastAPI REST backend, SQLite persistence, structured student profiles, a deterministic eligibility engine, application tracking, operational freshness monitoring, a rule-based guidance service, local opportunity collection and validation, and explainable personalized recommendations.

### 🚀 Implemented Milestones

| Milestone | Implementation |
|---|---|
| M0 | Technical Foundation |
| M1 | Opportunity Catalog |
| M2 | Student Profiles & Explainable Eligibility |
| M3 | Application Tracking |
| M4 | Operational Review & Source Freshness |
| M5 | Basic Rule-Based Opportunity Guidance |
| M6 | Local Opportunity Collection Pipeline |
| M7 | Student Readiness & Personalized Recommendations |

---

## 💎 Key Features

### 🎯 1. Opportunity Catalog — M1

- Structured opportunity records
- Scholarships, internships, grants, competitions, and educational programs
- Keyword-based search
- Category-based filtering
- Opportunity details including provider, description, deadline, location, funding, and eligibility criteria
- SQLite persistence and Pydantic validation
- Opportunity retrieval by ID
- React frontend integration
- Clearly identified demo opportunity records

### 👤 2. Student Profile Management — M2

- Student profile creation, retrieval, and updating
- Education level and degree information
- Field of study and institution details
- Current academic year and graduation year
- Academic score and score type
- Structured profile information for eligibility evaluation and guidance

### 📊 3. Profile Completeness Analysis — M2

- Evaluation of required profile fields
- Missing information identification
- Completed and required field counts
- Completeness percentage
- Complete or incomplete profile status

### ⚖️ 4. Explainable Eligibility Engine — M2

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
| 🟢 Eligible | All evaluated mandatory requirements are satisfied |
| 🔴 Ineligible | At least one known mandatory requirement is not satisfied |
| 🟡 Needs Information | Required student information is missing |
| ⚪ Uncertain | Requirements cannot be reliably evaluated |

The system does not assume unknown mandatory requirements are satisfied.

### 📋 5. Application Tracking — M3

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

> Application Tracking does not submit applications to external websites. It records and organizes student-managed application progress.

### 🔄 6. Operational Review & Source Freshness — M4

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

> M4 currently tracks freshness metadata and presents operational status. It does not automatically visit source websites, collect listings, or independently verify their content.

### 💡 7. Basic Opportunity Guidance — M5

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

> M5 currently provides rule-based guidance. It does not connect to an external LLM or AI provider.

### 📦 8. Local Opportunity Collection Pipeline — M6

M6 provides a controlled pipeline for importing opportunity records from local payloads without automatically collecting data from third-party websites.

- Registered local source validation
- Payload and opportunity record validation
- Basic duplicate detection against the catalog and within an incoming batch
- Accepted, rejected, and duplicate record counts
- Structured validation errors and import summary
- Source registry and source review documentation
- Collection API endpoints and automated tests

> M6 is a local-data pipeline only. External portal access, scraping, scheduled website collection, and automated third-party integrations are not implemented.

### 🌟 9. Student Readiness & Personalized Recommendations — M7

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

Match scores represent relevance, not acceptance probability. Eligibility remains separately evaluated by the deterministic eligibility engine. Opportunities without structured requirements are marked Uncertain rather than assumed eligible.

Guidance is informational and does not determine, guarantee, or override eligibility results. The deterministic eligibility engine remains responsible for eligibility evaluation.

---

## 🏗️ System Architecture

<div align="center">

**🎓 Student → 💜 Frontend → ⚡ Backend → 🧠 Intelligence → 🗄️ Data**

*An explainable, modular, student-centric opportunity intelligence system*

</div>

```mermaid
flowchart TB

    %% =========================
    %% STUDENT PRESENTATION
    %% =========================

    Student(["🎓 STUDENT USER"])

    subgraph FRONTEND["💜 PRESENTATION LAYER"]
        direction TB
        UI["🖥️ React + Vite Frontend<br/>Interactive Student Dashboard"]
        Features["🔎 Opportunity Discovery<br/>👤 Profile Management<br/>📋 Application Tracking<br/>💡 Guidance & Recommendations"]
        UI --> Features
    end

    %% =========================
    %% BACKEND API
    %% =========================

    subgraph BACKEND["⚡ APPLICATION LAYER — FastAPI"]
        direction TB

        API["🌐 REST API<br/>Request Handling & Routing"]

        subgraph CORE["🧩 CORE BUSINESS SERVICES"]
            direction LR
            Profile["👤 Student Profile<br/>Service"]
            Catalog["🎯 Opportunity<br/>Catalog"]
            Eligibility["✅ Explainable<br/>Eligibility Engine"]
            Tracker["📋 Application<br/>Tracking"]
        end

        subgraph INTELLIGENCE["🧠 STUDENT INTELLIGENCE SERVICES"]
            direction LR
            Guidance["💡 Rule-Based<br/>Guidance"]
            Recommendation["🌟 Personalized<br/>Recommendation Engine"]
            Freshness["🔄 Source Freshness<br/>Monitoring"]
        end

        subgraph PIPELINE["📦 LOCAL DATA COLLECTION PIPELINE"]
            direction LR
            Collection["📥 Data Collection"]
            Validation["🛡️ Data Validation"]
            Dedup["🔍 Duplicate Detection"]
            Collection --> Validation --> Dedup
        end

        API --> CORE
        API --> INTELLIGENCE
        API --> PIPELINE
    end

    %% =========================
    %% DATA LAYER
    %% =========================

    subgraph DATA["🗄️ DATA & STORAGE LAYER"]
        direction LR
        LocalData["📚 Local Curated<br/>Opportunity Data"]
        DB[("🗃️ SQLite Database")]
    end

    %% =========================
    %% FUTURE EXTENSIONS
    %% =========================

    subgraph FUTURE["🚀 FUTURE EXTENSIONS — NOT IMPLEMENTED"]
        direction LR
        External["🌍 Approved External<br/>Data Source Integrations"]
        LLM["🤖 Optional LLM<br/>AI Assistance"]
    end

    %% =========================
    %% SYSTEM FLOW
    %% =========================

    Student --> UI
    Features <--> API

    Profile --> Eligibility
    Catalog --> Eligibility
    Profile --> Recommendation
    Eligibility --> Recommendation
    Catalog --> Guidance

    CORE <--> DB
    INTELLIGENCE <--> DB
    Dedup --> DB

    LocalData --> Collection

    External -. "Future Integration" .-> Collection
    LLM -. "Future AI Assistance" .-> Guidance

    %% =========================
    %% STYLING
    %% =========================

    classDef student fill:#fce7f3,stroke:#db2777,color:#831843,stroke-width:2px
    classDef frontend fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef backend fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef intelligence fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef pipeline fill:#ffedd5,stroke:#ea580c,color:#9a3412,stroke-width:2px
    classDef storage fill:#d1fae5,stroke:#059669,color:#064e3b,stroke-width:2px
    classDef future fill:#f3f4f6,stroke:#9ca3af,color:#374151,stroke-width:1px,stroke-dasharray:5 5

    class Student student
    class UI,Features frontend
    class API,Profile,Catalog,Eligibility,Tracker backend
    class Guidance,Recommendation,Freshness intelligence
    class Collection,Validation,Dedup pipeline
    class LocalData,DB storage
    class External,LLM future

    style FRONTEND fill:#f5f0ff,stroke:#a78bfa,stroke-width:2px
    style BACKEND fill:#eff6ff,stroke:#60a5fa,stroke-width:2px
    style CORE fill:#dbeafe,stroke:#93c5fd
    style INTELLIGENCE fill:#fffbeb,stroke:#fbbf24
    style PIPELINE fill:#fff7ed,stroke:#fb923c
    style DATA fill:#ecfdf5,stroke:#34d399,stroke-width:2px
    style FUTURE fill:#f9fafb,stroke:#9ca3af,stroke-width:2px,stroke-dasharray:5 5
```

### 🔄 System Workflow

| Layer | Responsibility |
|---|---|
| 🎓 Student | Explore opportunities, manage profile, track applications |
| 💜 React + Vite | Interactive dashboard and frontend experience |
| ⚡ FastAPI | REST API and communication between frontend and backend |
| 🧩 Core Services | Profiles, opportunity catalog, eligibility evaluation, application tracking |
| 🧠 Intelligence Services | Rule-based guidance, personalized recommendations, source freshness monitoring |
| 📦 Collection Pipeline | Local data collection, validation, duplicate detection |
| 🗄️ SQLite | Persistent storage for application data |
| 🚀 Future Extensions | Approved external data integrations and optional LLM assistance |

### ✨ Key Design Principles

- **Modular Architecture:** Each service has a focused responsibility.
- **Explainable Decisions:** Eligibility results are supported by criteria and explanations.
- **Data Quality:** Opportunity data is validated and checked for duplicates.
- **Student-Centric Intelligence:** Recommendations and guidance are generated using profile and opportunity information.
- **Responsible AI:** AI assistance is optional and cannot guarantee eligibility or override deterministic rules.
- **Transparent Limitations:** The current system uses local curated/sample data. External integrations and LLM assistance are future extensions.

---

## 🛠️ Technology Stack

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

## 📁 Project Structure

```text
ai-life-admin-navigator/
|
|-- backend/
|   |-- tests/
|   |   |-- test_health.py
|   |   |-- test_opportunities.py
|   |   |-- test_student_profiles.py
|   |   |-- test_application_routes.py
|   |   |-- test_source_freshness.py
|   |   |-- test_ai_guidance.py
|   |   |-- test_collection_pipeline.py
|   |   |-- test_recommendation_service.py
|   |   |-- test_recommendation_routes.py
|   |
|   |-- database.py
|   |-- init_database.py
|   |-- main.py
|   |-- requirements.txt
|   |
|   |-- opportunity_models.py
|   |-- opportunity_repository.py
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
|   |-- source_freshness_service.py
|   |
|   |-- ai_guidance_service.py
|   |-- ai_guidance_routes.py
|   |
|   |-- collection_models.py
|   |-- collection_validation_service.py
|   |-- collection_deduplication_service.py
|   |-- collection_repository.py
|   |-- collection_service.py
|   |-- collection_routes.py
|   |-- source_registry.py
|   |-- source_registry_routes.py
|   |
|   |-- recommendation_service.py
|   |-- recommendation_routes.py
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
|   |-- SECURITY_AND_PRIVACY.md
|   |-- ROADMAP.md
|   |-- M2_STUDENT_PROFILES_ELIGIBILITY.md
|   |-- COLLECTION_PIPELINE_DESIGN.md
|   |-- M6_COLLECTION_PIPELINE_DESIGN.md
|   |-- SOURCE_REVIEW_REGISTER.md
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

## 🌐 API Overview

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

## 💻 Installation & Local Setup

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

Backend URL:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

Health Endpoint:

`http://127.0.0.1:8000/health`

### 3. Setup Frontend

Open a second terminal from the project root:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL:

`http://localhost:5173`

---

## 🧪 Testing & Validation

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

### Latest Validation — M7

| Validation | Result |
|---|---|
| Backend automated test suite | 79 passed |
| Backend warning | 1 non-blocking Starlette deprecation warning |
| Frontend production build | Successful |
| Dashboard backend connection | Manually verified |
| Opportunity catalog frontend | Manually verified |
| Application tracker dashboard | Manually verified |
| Personalized recommendation cards | Manually verified |
| Recommendation API | HTTP 200 verified |
| Dashboard rendering | Verified |
| Source Monitoring UI | Verified |
| Basic Guidance UI | Verified |
| Backend health endpoint | Verified |

---

## 🗺️ Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Technical Foundation | Complete |
| M1 | Opportunity Catalog | Implemented |
| M2 | Student Profiles and Explainable Eligibility | Complete |
| M3 | Application Tracking | Implemented |
| M4 | Operational Review and Source Freshness Metadata | Implemented |
| M5 | Basic Rule-Based Opportunity Guidance | Implemented |
| M6 | Local Opportunity Collection Pipeline | Complete |
| M7 | Student Readiness and Personalized Recommendations | Implemented |

### M4 — Operational Review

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

### M7 — Student Readiness & Recommendations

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

### Future Development

- Improve recommendation scoring and readiness guidance using evaluation cases
- Expand supported structured eligibility criteria
- Add optional LLM guidance with privacy safeguards
- Add authentication and multi-user authorization
- Improve deployment, monitoring, and operational reliability
- Consider external source integrations only as a separately scoped future feature, subject to source permissions and reliability review

Any future AI provider integration will remain separate from deterministic eligibility evaluation and will not override eligibility engine outcomes.

---

## ⚠️ Current Limitations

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

Demo opportunity records are fictional and must not be interpreted as verified real-world opportunities.

---

## 📚 Documentation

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

---

## 🎯 Project Goals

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

## 👩‍💻 Author

**Rushika Patel**

Computer Engineering Student

### Repository

[GitHub — AI Life-Admin Navigator](https://github.com/rushikapatel-016/ai-life-admin-navigator)

---

<p align="center">
  <strong>Built with curiosity, engineering discipline, and a vision for smarter student opportunities. ✨</strong>
</p>

<p align="center">
  <em>Discover better. Prepare smarter. Navigate your future.</em>
</p>

---

*Project status: M0–M7 implemented. The platform currently uses local curated/sample data. External portal access, automatic third-party website collection, live source verification, authentication, deployment, and external LLM integration are not implemented.*
