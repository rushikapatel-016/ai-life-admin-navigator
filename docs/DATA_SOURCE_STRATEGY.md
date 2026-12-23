# Data Source Strategy

## 1. Objective

Collect reliable opportunity information from approved sources.

## 2. Source Selection

Start with a small number of official sources.

Possible categories:

- University websites
- Government scholarship portals
- Official internship portals
- Official competition organizers

Specific sources must be selected and reviewed before collection begins.

## 3. Source Approval

For each source, verify:

- Access permissions
- Applicable terms
- Available collection methods
- Collection feasibility
- Update frequency

Record the approval decision and responsible reviewer.

## 4. Collection Process

1. Retrieve approved listings.
2. Extract opportunity fields.
3. Validate extracted information.
4. Normalize dates and locations.
5. Identify duplicate listings.
6. Preserve original source references.
7. Record verification evidence.
8. Record material changes.
9. Flag uncertain records for review.
10. Record collection outcomes.

## 5. Duplicate Handling

Compare relevant listing information.

Preserve source references when multiple listings describe the same opportunity.

Flag ambiguous duplicates for review.

## 6. Freshness

Set a check interval for each approved source.

Record attempted checks separately from successful verification.

Mark opportunities expired after their deadlines.

Flag stale listings for review.

Repeated failures must not update successful verification timestamps.

## 7. Data Quality

Do not invent missing values.

Preserve original requirement text.

Flag incomplete or ambiguous requirements.

## 8. Change History

Record material changes to:

- Deadlines
- Eligibility requirements
- Locations
- Application links
- Listing status

Retain supporting source evidence.

## 9. Demo Data

data/opportunities.json contains fictional DEMO DATA.

Demo records must:

- Be visibly labeled
- Remain separate from verified records
- Never be presented as real opportunities