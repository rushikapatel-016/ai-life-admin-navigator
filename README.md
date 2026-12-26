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
</p>

<p align="center">
  <img src="https://img.shields.io/badge/M0-Completed-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M1-Completed-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M2-Completed-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/M3-In%20Progress-lightgrey?style=flat-square"/>
</p>

---

## Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and preparing for applications.

Students frequently encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

This project aims to bring opportunity discovery and eligibility evaluation into a centralized, structured, and transparent system.

The platform combines a RESTful backend, a web-based frontend, structured student profiles, and a deterministic eligibility engine to provide a foundation for intelligent opportunity navigation.

**The current implementation covers the technical foundation, opportunity catalog, student profile management, and explainable eligibility evaluation.**

---

## Key Features

### 1. Opportunity Catalog — M1 Completed

A structured catalog that enables students to explore and retrieve educational and career opportunities.

- Centralized opportunity records
- Support for scholarships, internships, grants, competitions, and educational programs
- Keyword-based opportunity search
- Category-based filtering
- Structured opportunity information
- Deadline, location, funding, provider, and eligibility criteria fields
- SQLite-based persistence
- Pydantic validation
- Duplicate opportunity ID prevention
- REST API for opportunity creation and retrieval
- React frontend integration
- Clearly identified demo opportunity records

### 2. Student Profile Management — M2 Completed

A structured student profile system that stores academic and educational information for eligibility evaluation.

- Student profile creation
- Profile retrieval
- Profile updating
- Structured academic and personal qualification fields
- Education level and degree information
- Field of study and institution details
- Current academic year and graduation year
- Academic score and score type
- SQLite-based profile persistence
- Pydantic model validation
- REST API integration

### 3. Profile Completeness Analysis — M2 Completed

A profile completeness service that identifies whether sufficient student information is available for opportunity evaluation.

- Evaluation of eight required profile fields
- Identification of missing information
- Completed field count
- Total required field count
- Completeness percentage
- Complete or incomplete profile status

### 4. Explainable Eligibility Engine — M2 Completed

A deterministic rule-based engine that evaluates student information against structured opportunity requirements.

- Eligibility evaluation using student profiles
- Requirement-level evaluation results
- Equality comparisons
- Minimum and maximum comparisons
- Academic field matching
- Missing student information detection
- Unsupported requirement identification
- Unknown requirement handling
- Transparent eligibility explanations
- Structured API responses

#### Eligibility Outcomes

| Status | Description |
|---|---|
| Eligible | All evaluated requirements are satisfied |
| Ineligible | At least one known requirement is not satisfied |
| Needs Information | Required student information is missing |
| Uncertain | Requirements cannot be reliably evaluated |

The system does not automatically assume unknown mandatory requirements are satisfied.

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

The application follows a modular monolithic architecture, separating API routes, business logic, data models, and database access.

This approach keeps the initial implementation manageable while providing a foundation for future expansion.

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
          +----------+----------+
          |          |          |
          v          v          v
     OPPORTUNITY  STUDENT   ELIGIBILITY
       CATALOG    PROFILE     ENGINE
          |          |          |
          +----------+----------+
                     |
                     v
               SQLITE DATABASE
                     |
                     v
          STRUCTURED OPPORTUNITY
                  RECORDS
                     |
                     v
          FUTURE APPROVED DATA
                 SOURCES
```

---

## Project Structure

```text
ai-life-admin-navigator/
│
├── backend/
│   ├── tests/
│   ├── database.py
│   ├── init_database.py
│   ├── main.py
│   ├── requirements.txt
│   │
│   ├── opportunity_models.py
│   ├── opportunity_repository.py
│   ├── opportunity_routes.py
│   │
│   ├── student_models.py
│   ├── student_repository.py
│   ├── student_routes.py
│   ├── profile_service.py
│   │
│   ├── eligibility_engine.py
│   ├── eligibility_routes.py
│   ├── field_matching.py
│   │
│   ├── test_eligibility_engine.py
│   ├── test_eligibility_comprehensive.py
│   └── test_field_matching.py
│
├── data/
│   ├── ELIGIBILITY_ENGINE_DESIGN.md
│   └── opportunities.json
│
├── docs/
│   ├── API_SPECIFICATION.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE_DESIGN.md
│   ├── DATA_SOURCE_STRATEGY.md
│   ├── M2_STUDENT_PROFILES_ELIGIBILITY.md
│   ├── ROADMAP.md
│   └── SECURITY_AND_PRIVACY.md
│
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
│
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
| POST | `/opportunities/` | Create opportunity record |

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
| POST | `/eligibility/{profile_id}/{opportunity_id}` | Evaluate student eligibility for an opportunity |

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

Navigate to the project directory:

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

Activate the environment:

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

Start the backend server:

```powershell
python -m uvicorn main:app --reload
```

Backend:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

Health Endpoint:

`http://127.0.0.1:8000/health`

### 3. Setup Frontend

Open a second terminal in the project root.

Navigate to the frontend:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Start the frontend development server:

```powershell
npm run dev
```

Frontend:

`http://localhost:5173`

---

## Testing and Validation

Backend automated tests are implemented using Pytest.

Run tests from the backend directory:

```powershell
python -m pytest -v
```

### Test Coverage

The implemented test suite includes:

- Backend health verification
- Opportunity API functionality
- Opportunity data validation
- Duplicate record rejection
- Student profile creation and retrieval
- Student profile updating
- Profile completeness calculation
- Eligibility rule evaluation
- Eligibility status aggregation
- Academic field matching
- Missing information handling
- Unsupported requirement handling

### Latest Recorded Validation

| Validation | Result |
|---|---|
| Backend automated tests | 26 passed |
| Backend warnings | 1 deprecation warning |
| Frontend production build | Successful |
| Student profile API | Manually verified |
| Profile completeness API | Manually verified |
| Eligibility API | Manually verified |
| Git repository synchronization | Verified |

---

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Technical Foundation | Completed |
| M1 | Opportunity Catalog | Completed |
| M2 | Student Profiles & Explainable Eligibility | Completed |
| M3 | Application Tracking | Planned |
| M4 | Operational Review & Source Freshness | Planned |
| M5 | Optional AI Assistance | Planned |

### M0 — Technical Foundation

- FastAPI backend initialization
- React and Vite frontend initialization
- SQLite connection setup
- Backend health endpoint
- Frontend-backend connectivity
- Initial project structure and documentation
- Git and GitHub integration

### M1 — Opportunity Catalog

- Opportunity data model
- SQLite opportunity storage
- Database initialization
- Opportunity API endpoints
- Opportunity search and filtering
- Data validation
- React catalog integration
- Automated API tests

### M2 — Student Profiles & Eligibility

- Student profile models and persistence
- Profile CRUD endpoints
- Profile completeness service
- Explainable eligibility engine
- Eligibility status aggregation
- Academic field matching
- Requirement-level explanations
- Student and eligibility API integration
- Frontend eligibility integration
- Automated backend tests
- M2 design and implementation documentation

### M3 — Application Tracking

Planned capabilities:

- Save and bookmark opportunities
- Track application status
- Record deadlines and application dates
- Manage preparation tasks
- Track required documents
- Store application notes
- Create an application tracking dashboard
- Filter applications by status

### M4 — Operational Review & Source Freshness

Planned capabilities:

- Approved opportunity source integrations
- Source attribution and evidence
- Opportunity information freshness tracking
- Successful verification timestamps
- Failed source check tracking
- Outdated opportunity detection
- Data integrity and operational review

### M5 — Optional AI Assistance

Planned capabilities:

- AI-powered requirement explanations
- Application preparation suggestions
- Personalized opportunity guidance
- Missing information assistance
- AI-supported application readiness

AI assistance will remain separate from deterministic eligibility evaluation.

---

## Current Limitations

The current implementation is an evolving MVP.

- The opportunity catalog currently includes demo records.
- Automated collection from approved real-world sources is not implemented.
- Real-world opportunity source verification is not implemented.
- Source freshness monitoring is not implemented.
- Application tracking is planned for M3.
- Authentication and multi-user authorization are not implemented.
- Eligibility evaluation supports a limited structured requirement format.
- External application submission is not supported.
- AI assistance is planned for a future milestone.

Demo records are fictional and must not be interpreted as verified real opportunities.

---

## Documentation

Detailed technical documentation is maintained within the repository.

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

*This project is under active development. M0, M1, and M2 are completed. Subsequent milestones will expand the platform's application management, source monitoring, and intelligent assistance capabilities.*
