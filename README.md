# AI Life-Admin Navigator
### Student Opportunity Intelligence Platform

<p align="center">
  <strong>Discover opportunities. Understand eligibility. Navigate your future.</strong>
</p>

<p align="center">
  A student-centric intelligence platform that brings opportunity discovery,
  eligibility analysis, application tracking, and personalized readiness guidance
  into one structured experience.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Portfolio%20MVP-6C63FF?style=for-the-badge" alt="Portfolio MVP"/>
  <img src="https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react&logoColor=black" alt="React"/>
  <img src="https://img.shields.io/badge/Build-Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite"/>
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/M0--M8-Implemented-success?style=flat-square" alt="M0-M8 Implemented"/>
  <img src="https://img.shields.io/badge/Architecture-Modular-8A63D2?style=flat-square" alt="Modular Architecture"/>
  <img src="https://img.shields.io/badge/Decisions-Explainable-00897B?style=flat-square" alt="Explainable Decisions"/>
  <img src="https://img.shields.io/badge/Deployment-Not%20Yet%20Implemented-orange?style=flat-square" alt="Deployment Pending"/>
</p>

---

## Project Overview

AI Life-Admin Navigator is a student-focused opportunity intelligence platform designed to simplify the process of discovering educational and career opportunities, understanding eligibility requirements, and organizing applications.

Students often encounter fragmented information, complicated eligibility conditions, incomplete requirements, and missed deadlines while searching for scholarships, internships, grants, competitions, and educational programs.

The platform brings opportunity discovery, transparent eligibility evaluation, application progress tracking, source-freshness metadata, and personalized guidance into a structured web application.

The project combines a React frontend, FastAPI REST backend, SQLite persistence, structured student profiles, a deterministic eligibility engine, application tracking, operational freshness monitoring, a rule-based guidance service, local opportunity collection and validation, and explainable personalized recommendations.

### Current Implementation

**M0–M8 have been implemented and reviewed.**

| Milestone | Implementation | Status |
|---|---|---|
| M0 | Technical Foundation | Complete |
| M1 | Opportunity Catalog | Complete |
| M2 | Student Profiles & Explainable Eligibility | Complete |
| M3 | Application Tracking | Complete |
| M4 | Operational Review & Freshness Metadata | Complete |
| M5 | Basic Opportunity Guidance | Complete |
| M6 | Local Opportunity Collection Pipeline | Complete |
| M7 | Student Readiness & Personalized Recommendations | Complete |
| M8 | UI Polish & User Experience Verification | Complete |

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

### 8. Local Opportunity Collection Pipeline — M6

M6 provides a controlled pipeline for importing opportunity records from local payloads without automatically collecting data from third-party websites.

- Registered local source validation
- Payload and opportunity record validation
- Basic duplicate detection against the catalog and within an incoming batch
- Accepted, rejected, and duplicate record counts
- Structured validation errors and import summary
- Source registry and source review documentation
- Collection API endpoints and automated tests

**M6 is a local-data pipeline only. External portal access, scraping, scheduled website collection, and automated third-party integrations are not implemented.**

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

Match scores represent relevance, not acceptance probability. Eligibility remains separately evaluated by the deterministic eligibility engine. Opportunities without structured requirements are marked Uncertain rather than assumed eligible.

Guidance is informational and does not determine, guarantee, or override eligibility results. The deterministic eligibility engine remains responsible for eligibility evaluation.

### 10. UI Polish and User Experience — M8

M8 focused on improving usability, responsiveness, and frontend reliability without expanding the project's core scope.

- Responsive layout verification across mobile, tablet, laptop, and desktop screen sizes
- Dashboard and navigation review
- Opportunity discovery and category-filter testing
- Student profile and eligibility interface review
- Application tracker CRUD and status persistence verification
- Source Monitoring interface review
- Recommendation cards and opportunity guidance review
- Friendly empty states for filtered opportunity results
- Backend connection and disconnection state handling
- Graceful error messages when the backend is unavailable
- Frontend recovery verification after restarting the backend
- Production frontend build validation
- Final UI review across application pages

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

The platform follows a layered architecture connecting the student interface, API layer, core business services, intelligence services, local data pipeline, and persistent storage.

```mermaid
flowchart TB
    Student(["STUDENT USER"])

    subgraph PRESENTATION["PRESENTATION LAYER"]
        UI["React + Vite Frontend"]
        Dashboard["Dashboard & Navigation"]
        Discover["Opportunity Discovery"]
        ProfileUI["Student Profile"]
        TrackerUI["Application Tracker"]
        UI --> Dashboard
        UI --> Discover
        UI --> ProfileUI
        UI --> TrackerUI
    end

    subgraph APPLICATION["APPLICATION LAYER"]
        API["FastAPI REST API"]

        subgraph CORE["CORE BUSINESS SERVICES"]
            Catalog["Opportunity Catalog"]
            Profiles["Profile Management"]
            Eligibility["Explainable Eligibility Engine"]
            Applications["Application Tracking"]
        end

        subgraph INTELLIGENCE["STUDENT INTELLIGENCE SERVICES"]
            Guidance["Rule-Based Guidance"]
            Recommendations["Personalized Recommendations"]
            Freshness["Source Freshness Monitoring"]
        end

        subgraph PIPELINE["LOCAL DATA PIPELINE"]
            Collection["Local Data Collection"]
            Validation["Record Validation"]
            Dedup["Duplicate Detection"]
            Collection --> Validation --> Dedup
        end

        API --> CORE
        API --> INTELLIGENCE
        API --> PIPELINE
    end

    subgraph STORAGE["DATA & PERSISTENCE LAYER"]
        LocalData["Curated / Sample Opportunity Data"]
        SQLite[("SQLite Database")]
    end

    subgraph FUTURE["FUTURE EXTENSIONS — NOT IMPLEMENTED"]
        Integrations["Approved External Data Integrations"]
        LLM["Optional LLM Assistance"]
        Deployment["Production Deployment"]
    end

    Student --> UI
    Dashboard --> API
    Discover --> API
    ProfileUI --> API
    TrackerUI --> API

    Profiles --> Eligibility
    Catalog --> Eligibility
    Profiles --> Recommendations
    Eligibility --> Recommendations
    Catalog --> Guidance

    CORE <--> SQLite
    INTELLIGENCE <--> SQLite
    Dedup --> SQLite
    LocalData --> Collection

    Integrations -. Future Integration .-> Collection
    LLM -. Future AI Assistance .-> Guidance
    Deployment -. Future Release .-> UI
    Deployment -. Future Release .-> API

    classDef student fill:#fce7f3,stroke:#db2777,color:#831843,stroke-width:2px
    classDef frontend fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef backend fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef intelligence fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef pipeline fill:#ffedd5,stroke:#ea580c,color:#9a3412,stroke-width:2px
    classDef storage fill:#d1fae5,stroke:#059669,color:#064e3b,stroke-width:2px
    classDef future fill:#f3f4f6,stroke:#9ca3af,color:#374151,stroke-width:1px,stroke-dasharray:5 5

    class Student student
    class UI,Dashboard,Discover,ProfileUI,TrackerUI frontend
    class API,Catalog,Profiles,Eligibility,Applications backend
    class Guidance,Recommendations,Freshness intelligence
    class Collection,Validation,Dedup pipeline
    class LocalData,SQLite storage
    class Integrations,LLM,Deployment future