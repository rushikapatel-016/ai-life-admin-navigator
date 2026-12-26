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
  <img src="https://img.shields.io/badge/M4-Next%20Milestone-lightgrey?style=flat-square"/>
</p>

---

## Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and organizing applications.

Students often encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

The platform aims to centralize opportunity discovery, transparent eligibility evaluation, and application progress tracking within a structured web application.

The project combines a React frontend, FastAPI REST backend, SQLite persistence, structured student profiles, and a deterministic eligibility engine.

**Current implementation: M0 Technical Foundation, M1 Opportunity Catalog, M2 Student Profiles and Explainable Eligibility, and M3 Application Tracking.**

---

## Key Features

### 1. Opportunity Catalog — M1

A centralized catalog for exploring educational and career opportunities.

- Structured opportunity records
- Scholarships, internships, grants, competitions, and educational programs
- Keyword-based search
- Category-based filtering
- Opportunity details including provider, description, deadline, location, funding, and eligibility criteria
- SQLite-based persistence
- Pydantic data validation
- Opportunity retrieval by ID
- React frontend integration
- Clearly identified demo opportunity records

### 2. Student Profile Management — M2

A structured student profile system that stores information required for eligibility evaluation.

- Student profile creation
- Profile retrieval
- Profile updating
- Education level and degree information
- Field of study and institution details
- Current academic year and graduation year
- Academic score and score type
- SQLite-based persistence
- Pydantic model validation

### 3. Profile Completeness Analysis — M2

A service that identifies whether sufficient student information is available for eligibility evaluation.

- Evaluation of required profile fields
- Missing information identification
- Completed and required field counts
- Completeness percentage
- Complete or incomplete profile status

### 4. Explainable Eligibility Engine — M2

A deterministic rule-based engine that evaluates student information against structured opportunity requirements.

- Eligibility evaluation using student profiles
- Requirement-level evaluation results
- Equality comparisons
- Minimum and maximum comparisons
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

A backend-connected application tracker that helps students organize saved opportunities and monitor their progress.

- Save opportunities to an application tracker
- Associate application records with student profiles
- Retrieve tracked applications
- Prevent duplicate tracking of the same opportunity by a student
- Update application status
- Add and update application notes
- Remove tracked applications
- Record submission timestamps when an application is marked Submitted
- Display tracked applications in the frontend
- Show application status and progress
- Manage application status through the user interface
- Display tracked application counts on the dashboard

#### Supported Application Statuses

| Status | Purpose |
|---|---|
| Saved | Opportunity has been saved for consideration |
| Preparing | Student is preparing an application |
| Ready to Apply | Preparation is complete |
| Submitted | Application has been submitted externally |
| Accepted | Application has been accepted |
| Rejected | Application was rejected |
| Withdrawn | Student withdrew the application |

**Application Tracking does not submit applications to external websites.** It records and organizes student-managed application progress.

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

This approach keeps the MVP maintainable while providing a foundation for future expansion.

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
        +--------------+--------------+
        |              |              |
        v              v              v
   OPPORTUNITY     STUDENT       ELIGIBILITY
     CATALOG       PROFILE         ENGINE
        |              |              |
        +--------------+--------------+
                       |
                       v
                APPLICATION
                  TRACKING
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

Interactive API documentation is available through FastAPI Swagger UI.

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
```

Navigate to the project:

```powershell
cd ai-life-admin-navigator
```

### 2. Setup Backend

Navigate to the backend:

```powershell
cd backend
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Initialize the database:

```powershell
python init_database.py
```

Start the backend:

```powershell
python -m uvicorn main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

Health Endpoint:

`http://127.0.0.1:8000/health`

### 3. Setup Frontend

Open a second terminal from the project root.

Navigate to the frontend:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Start the frontend:

```powershell
npm run dev
```

Frontend URL:

`http://localhost:5173`

---

## Testing and Validation

Backend automated tests are implemented using Pytest.

Run the complete backend test suite from the backend directory:

```powershell
python -m pytest tests -v
```

### Test Coverage

- Backend health verification
- Database connection verification
- Opportunity API listing and retrieval
- Opportunity search and category filtering
- Empty catalog behavior
- Student profile creation and retrieval
- Student profile updating
- Duplicate profile rejection
- Profile completeness calculation
- Application creation and retrieval
- Duplicate application prevention
- Application status updates
- Submission timestamp behavior
- Invalid application status handling
- Application deletion
- Missing record handling

### Latest Recorded Validation — M3

| Validation | Result |
|---|---|
| Backend automated tests | 31 passed |
| Application route tests | 12 passed |
| Frontend production build | Successful |
| Application Tracker UI | Rendered successfully |
| Backend connection | Verified |
| Manual application API testing | Completed |
| Git commit | `3d4b3f1` |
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
| M4 | Operational Review and Source Freshness | Next |
| M5 | Optional AI Assistance | Planned |

### M4 — Operational Review

Planned capabilities:

- Approved opportunity source integrations
- Source attribution and evidence
- Collection outcome monitoring
- Opportunity freshness tracking
- Successful verification timestamps
- Failed source check tracking
- Outdated opportunity detection
- Data quality review
- Operational monitoring

### M5 — Optional AI Assistance

Planned capabilities:

- Grounded requirement explanations
- Application preparation suggestions
- Missing information assistance
- Personalized opportunity guidance
- AI-supported application readiness

AI assistance will remain separate from deterministic eligibility evaluation and will not override eligibility engine outcomes.

---

## Current Limitations

The current implementation is an evolving MVP.

- The opportunity catalog currently contains demo records.
- Automated collection from approved real-world sources is not implemented.
- Real-world opportunity source verification is not implemented.
- Source freshness monitoring is not implemented.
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

*This project is under active development. M0, M2, and M3 are complete, and M1 is implemented. M4 will focus on operational review, approved source integration, and opportunity freshness monitoring.*
