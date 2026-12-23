# AI Life-Admin Navigator

AI Life-Admin Navigator is a platform that helps college students discover opportunities, understand eligibility, prepare applications, and track their progress.

## Problem

Students often search across multiple websites for scholarships, internships, grants, and competitions. Understanding requirements and managing deadlines can be difficult.

## Solution

Provide a centralized platform that helps students:

- Discover relevant opportunities.
- Understand eligibility requirements.
- Identify missing information.
- Prepare application materials.
- Track applications and deadlines.
- Check whether opportunity information is current.

## Technology Stack

### Frontend
- React
- Vite

### Backend
- Python
- FastAPI

### Database
- SQLite for initial development and MVP
- PostgreSQL may be considered later for production

### AI
- Optional AI-powered explanations and preparation suggestions.
- Eligibility decisions use documented rules.

## Project Structure

ai-life-admin-navigator/
├── backend/
├── frontend/
├── data/
│   ├── raw/
│   ├── processed/
│   └── opportunities.json
├── docs/
│   ├── API_SPECIFICATION.md
│   ├── ARCHITECTURE.md
│   ├── DATA_SOURCE_STRATEGY.md
│   ├── DATABASE_DESIGN.md
│   ├── ROADMAP.md
│   └── SECURITY_AND_PRIVACY.md
├── .gitignore
├── AGENTS.md
├── PRODUCT_SPEC.md
└── README.md

## Development Status

Current stage: Documentation and planning.

Next milestone: M0 — Technical Foundation.

## Demo Data

The records in data/opportunities.json are fictional DEMO DATA.

Demo records must be clearly labeled and must never appear as verified real opportunities.

## Documentation

See the docs/ directory for architecture, database design, API planning, data collection, privacy, and milestones.