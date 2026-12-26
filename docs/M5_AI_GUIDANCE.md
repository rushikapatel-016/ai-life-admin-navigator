# M5 — Optional AI Assistance

## 1. Overview

M5 introduces optional opportunity guidance to help students understand opportunity information and identify useful preparation steps.

The feature currently uses deterministic, rule-based guidance. It does not connect to an external Large Language Model (LLM) provider.

The guidance feature operates independently of the eligibility engine.

## 2. Current Implementation

Implemented capabilities:

- Retrieve student profile and opportunity information
- Identify missing profile information relevant to guidance
- Generate basic opportunity preparation suggestions
- Highlight opportunity deadlines
- Remind students to review eligibility criteria
- Disclose fictional demo opportunity records
- Remind students to verify opportunities through official providers
- Return a guidance disclaimer
- Display guidance within the React frontend

## 3. API Endpoint

### GET `/ai-guidance/{profile_id}/{opportunity_id}`

Purpose:

Retrieve basic guidance for a student profile and a selected opportunity.

Path Parameters:

| Parameter | Description |
|---|---|
| `profile_id` | Student profile identifier |
| `opportunity_id` | Opportunity identifier |

Successful Response:

- Student and opportunity guidance context
- Guidance type
- Missing profile information
- Guidance suggestions
- Disclaimer

Current guidance type:

`basic_fallback`

This identifies the currently implemented rule-based guidance.

Error Responses:

| HTTP Status | Meaning |
|---|---|
| 404 | Student profile or opportunity not found |

## 4. Guidance Context

The current guidance context may include:

### Student Information

- Country
- State
- Education level
- Degree
- Field of study
- Institution
- Current academic year
- Graduation year
- Academic score
- Academic score type

### Opportunity Information

- Opportunity title
- Category
- Description
- Eligibility criteria
- Deadline
- Funding information
- Opportunity status
- Demo classification
- Verification status

Full student names are excluded from the guidance context.

## 5. Guidance Rules

The current rule-based service can:

- Identify relevant missing student information
- Remind students to review opportunity deadlines
- Suggest reviewing listed eligibility criteria
- Warn students when an opportunity is fictional demo data
- Recommend confirmation through the official provider when verification is incomplete

Guidance suggestions are informational and do not independently determine eligibility.

## 6. Eligibility Separation

The deterministic eligibility engine remains responsible for eligibility evaluation.

AI guidance:

- Does not override eligibility outcomes
- Does not guarantee that a student qualifies
- Does not replace requirement-level evaluation
- Does not assume unknown mandatory requirements are satisfied
- Does not independently verify opportunity information

Eligibility outcomes remain:

- Eligible
- Ineligible
- Needs Information
- Uncertain

## 7. Limitations

Current M5 implementation:

- Uses basic rule-based guidance
- Does not connect to an external LLM
- Does not generate natural-language responses using a language model
- Does not automatically research opportunities
- Does not verify official opportunity sources
- Does not submit applications
- Does not guarantee eligibility or application success

## 8. Future Improvements

Potential future development:

- Optional LLM-powered explanations
- Grounded natural-language requirement explanations
- Personalized application preparation suggestions
- Evidence-based responses using structured opportunity data
- Evaluation of guidance quality and factual consistency
- Explicit consent before sending personal information to external AI providers
- Data minimization and privacy controls
- Protection against AI-generated unsupported eligibility claims

Any future LLM integration must preserve deterministic eligibility evaluation and clearly distinguish verified source facts from AI-generated suggestions.

## 9. Validation

M5 validation includes:

- Missing profile information detection
- Guidance generation and disclaimer checks
- Guidance context validation
- Missing profile handling
- Missing opportunity handling
- API error handling
- Dedicated AI guidance tests
- Full backend automated test suite
- Frontend production build
- Manual browser integration check

Latest recorded validation:

- Dedicated AI guidance tests: 8 passed
- Full backend test suite: 49 passed
- Frontend production build: Successful
- Browser guidance integration: Verified

---

**M5 Status: Implemented — Basic Rule-Based Guidance**

External LLM integration remains future work.
