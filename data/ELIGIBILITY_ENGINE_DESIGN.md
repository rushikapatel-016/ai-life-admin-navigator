
# Eligibility Engine Design

## 1. Purpose

The Eligibility Engine evaluates student profiles against opportunity requirements and provides transparent, explainable eligibility results.

The engine uses deterministic rules rather than guessing eligibility with AI.

## 2. Eligibility Statuses

- Eligible: All known mandatory requirements are satisfied.
- Ineligible: At least one mandatory requirement is definitively not satisfied.
- Needs Information: Required profile information is missing.
- Uncertain: Requirements are ambiguous, unsupported, or cannot be reliably evaluated.

## 3. Supported Requirement Types

The initial engine supports:

- Country
- Education Level
- Degree
- Field of Study
- Current Academic Year
- Graduation Year
- Minimum Academic Score

## 4. Evaluation Principles

- Missing information must never be treated as satisfied.
- Every evaluated requirement must produce an explanation.
- A failed mandatory requirement results in Ineligible.
- Unknown or unsupported requirements must not be guessed.
- Eligibility and profile completeness are separate concepts.
- Eligibility and application readiness are separate concepts.
- AI assistance cannot override deterministic eligibility decisions.

## 5. Decision Priority

1. Evaluate every supported requirement.
2. Identify definitively failed mandatory requirements.
3. Identify missing profile information.
4. Identify ambiguous or unsupported requirements.
5. Determine the final eligibility status.

Decision precedence:

- Any failed mandatory requirement: Ineligible
- Otherwise, missing required information: Needs Information
- Otherwise, unsupported or ambiguous requirements: Uncertain
- Otherwise, all mandatory requirements satisfied: Eligible

## 6. Evaluation Result

Each eligibility evaluation should return:

- Student Profile ID
- Opportunity ID
- Overall Eligibility Status
- Requirement-by-Requirement Results
- Reasons for Failed Requirements
- Missing Information
- Unsupported or Ambiguous Requirements
- Evaluation Timestamp

## 7. Future Improvements

- More requirement types
- Opportunity-specific rule configuration
- Eligibility API endpoint
- Frontend eligibility display
- Automated eligibility testing
- Optional AI-generated explanations
