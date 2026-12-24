
# AI Life-Admin Navigator

An intelligent Student Opportunity Intelligence Platform designed to help students discover opportunities, understand their eligibility, identify missing requirements, prepare applications, and manage their progress.

The platform aims to simplify the process of finding scholarships, internships, grants, competitions, educational programs, and other student opportunities through structured data, explainable eligibility rules, and intelligent assistance.

---

## Project Overview

Students often struggle to discover relevant opportunities because information is scattered across multiple websites, eligibility requirements are complex, and deadlines are easy to miss.

AI Life-Admin Navigator aims to solve this problem by providing a centralized platform that helps students:

- Discover relevant educational and career opportunities.
- Understand eligibility requirements through transparent rules.
- Identify missing profile information and requirements.
- Track application preparation and progress.
- Monitor opportunity information and source freshness.
- Receive optional AI-powered explanations and preparation suggestions.

The goal is to build a reliable, explainable, and student-focused opportunity intelligence system.

---

## Core Features

### Opportunity Discovery

- Centralized opportunity catalog.
- Scholarships, internships, grants, competitions, and educational programs.
- Structured opportunity information.
- Source attribution and evidence tracking.
- Opportunity categorization and filtering.
- Search opportunities by keyword.
- REST API for creating and retrieving opportunity records.
- SQLite-based opportunity storage.
- Clearly labeled demo opportunity records.

### Explainable Eligibility

- Rule-based eligibility evaluation.
- Clear eligibility outcomes.
- Documented eligibility requirements.
- Identification of missing information.
- Transparent explanations of eligibility decisions.

### Student Profile

- Structured student information.
- Academic and personal qualification details.
- Profile completeness tracking.
- Identification of information needed for eligibility evaluation.

### Application Tracking

- Save relevant opportunities.
- Track application preparation.
- Manage application progress and status.
- Organize deadlines and requirements.

### Source Monitoring

- Track opportunity information sources.
- Monitor information freshness.
- Record successful verification dates.
- Identify outdated or uncertain information.

### AI Assistance

- Optional AI-powered explanations.
- Application preparation suggestions.
- Requirement clarification.
- Personalized guidance based on available information.

AI assistance does not override documented eligibility rules or invent missing facts.

---

## Key Principles

- **Explainability:** Eligibility decisions are based on documented rules.
- **Transparency:** Opportunity information includes source attribution.
- **Reliability:** Unknown mandatory requirements are not assumed to be satisfied.
- **Data Integrity:** Opportunity records are validated, normalized, and deduplicated.
- **Privacy:** Student information is handled with appropriate security and privacy safeguards.
- **Automation:** Opportunity collection is designed around approved and reviewed data sources.
- **Honesty:** Demo records are clearly labeled and never presented as verified real opportunities.
- **AI Responsibility:** AI assists users but does not replace deterministic eligibility evaluation.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Frontend Build Tool | Vite |
| Backend | Python |
| Backend Framework | FastAPI |
| Database | SQLite |
| API Communication | REST API |
| Data Validation | Pydantic |
| Testing | Pytest |
| Version Control | Git |
| Repository Hosting | GitHub |

The initial implementation uses a modular monolithic architecture to keep development simple, maintainable, and suitable for future expansion.

---

## Project Structure

```text
ai-life-admin-navigator/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── init_database.py
│   ├── opportunity_models.py
│   ├── opportunity_repository.py
│   ├── opportunity_routes.py
│   ├── requirements.txt
│   └── tests/
│       ├── test_health.py
│       └── test_opportunities.py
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
│   └── vite.config.js
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── opportunities.json
│   └── navigator.db
│
├── docs/
│   ├── API_SPECIFICATION.md
│   ├── ARCHITECTURE.md
│   ├── DATA_SOURCE_STRATEGY.md
│   ├── DATABASE_DESIGN.md
│   ├── ROADMAP.md
│   └── SECURITY_AND_PRIVACY.md
│
├── .gitignore
├── AGENTS.md
├── PRODUCT_SPEC.md
└── README.md
```

---

## System Architecture

```text
             STUDENT
                │
                ▼
       REACT FRONTEND
          (Vite UI)
                │
          REST API
                │
                ▼
       FASTAPI BACKEND
                │
       ┌────────┴─────────┐
       │                  │
       ▼                  ▼
  BUSINESS LOGIC      AI ASSISTANCE
       │               (Optional)
       ▼
  ELIGIBILITY ENGINE
       │
       ▼
   SQLITE DATABASE
       │
       ▼
 OPPORTUNITY RECORDS
       │
       ▼
 APPROVED DATA SOURCES
```

---

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Technical Foundation | Completed |
| M1 | Opportunity Catalog | Completed |
| M2 | Student Profiles & Eligibility | Planned |
| M3 | Application Tracking | Planned |
| M4 | Operational Review & Freshness | Planned |
| M5 | Optional AI Assistance | Planned |

### Current Progress

**M0 – Technical Foundation Completed**

- Initial project structure established.
- FastAPI backend initialized.
- React + Vite frontend initialized.
- SQLite database connection configured.
- Backend health endpoint implemented.
- Frontend-backend connectivity verified.
- Initial backend tests implemented.
- Initial project documentation completed.
- GitHub repository initialized and synchronized.

**M1 – Opportunity Catalog Completed (Initial MVP)**

- SQLite opportunity table implemented.
- Pydantic opportunity validation model implemented.
- Opportunity repository and database initialization implemented.
- FastAPI opportunity endpoints implemented.
- Opportunity creation and retrieval supported.
- Keyword search and category filtering supported.
- Duplicate opportunity IDs rejected.
- Invalid opportunity data rejected.
- Demo opportunity record created and clearly labeled.
- React opportunity catalog connected to the backend.
- Opportunity search and category filters integrated.
- Opportunity details, deadlines, locations, funding, and eligibility criteria displayed.
- Dashboard updated with catalog connection status.
- Responsive catalog and dashboard styling implemented.
- Automated API tests added.
- All 9 backend tests passed.

**Current Limitation:** The catalog currently uses demo records. Automated collection from approved real-world opportunity sources, source verification, and freshness monitoring have not yet been implemented.

**Next Milestone:** M2 – Student Profiles & Explainable Eligibility

---

## Local Development

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Git

### Backend Setup

Open PowerShell in the project root:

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

Initialize the opportunity database:

```powershell
python init_database.py
```

Start the backend:

```powershell
python -m uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

Health Endpoint:

http://127.0.0.1:8000/health

### Frontend Setup

Open a second PowerShell terminal:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Start the development server:

```powershell
npm run dev
```

Frontend URL:

http://localhost:5173

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API root information |
| GET | `/health` | Backend health status |
| GET | `/opportunities/` | Retrieve opportunity catalog |
| GET | `/opportunities/?category=scholarship` | Filter by category |
| GET | `/opportunities/?search=keyword` | Search by keyword |
| POST | `/opportunities/` | Create an opportunity record |

The API uses Pydantic validation for opportunity creation and returns HTTP 409 for duplicate opportunity IDs and HTTP 422 for invalid request data.

---

## Testing

Run backend tests from the backend directory:

```powershell
python -m pytest -v
```

The current automated test suite includes:

- Root endpoint verification.
- Health endpoint verification.
- Database connectivity verification.
- Opportunity creation.
- Opportunity retrieval.
- Keyword search.
- Category filtering.
- Duplicate record rejection.
- Invalid data rejection.

**Latest test result: 9 passed.**

---

## Documentation

Additional project documentation is available in the `docs/` directory.

- `ARCHITECTURE.md` – System architecture and design.
- `API_SPECIFICATION.md` – API structure and endpoint specifications.
- `DATABASE_DESIGN.md` – Database schema and data relationships.
- `DATA_SOURCE_STRATEGY.md` – Opportunity collection and source strategy.
- `ROADMAP.md` – Development milestones and implementation plan.
- `SECURITY_AND_PRIVACY.md` – Security and privacy considerations.
- `PRODUCT_SPEC.md` – Product requirements and functional scope.
- `AGENTS.md` – Development guidelines and project principles.

---

## Project Goals

The long-term goal is to develop a practical, intelligent, and reliable platform that reduces the effort required for students to discover and manage educational and career opportunities.

The system will evolve incrementally, prioritizing reliable data, transparent eligibility logic, maintainable architecture, and useful student experiences before introducing advanced AI capabilities.

---

## Disclaimer

This project is currently under active development.

The initial release focuses on the technical foundation and opportunity catalog. Automated opportunity collection, eligibility evaluation, application tracking, source monitoring, and AI assistance will be implemented progressively.

Demo records are fictional and are clearly identified as demo data. They must not be interpreted as verified real opportunities.

The platform does not submit applications to external portals on behalf of users.

---

## Author

**Rushika Patel**

Computer Engineering Student

---

## Repository

GitHub: https://github.com/rushikapatel-016/ai-life-admin-navigator
