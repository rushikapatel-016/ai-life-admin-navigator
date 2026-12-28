
# Source Approval Checklist

## 1. Purpose

This checklist determines whether an external opportunity source is suitable for automated collection by the Student Opportunity Intelligence Platform.

A source must pass the required checks before its connector is implemented or enabled.

Approval decisions must be supported by documented evidence.

## 2. Source Identification

- [ ] Source name recorded
- [ ] Official URL recorded
- [ ] Source owner or organization identified
- [ ] Source category recorded
- [ ] Target opportunity types identified
- [ ] Source review document created
- [ ] Unique source ID assigned
- [ ] Source registration details prepared

## 3. Access and Permission

- [ ] Website terms reviewed
- [ ] Automated access rules reviewed
- [ ] robots.txt reviewed where applicable
- [ ] Official API investigated
- [ ] Official feeds investigated
- [ ] Public datasets investigated
- [ ] Required authentication identified
- [ ] Written permission requirements investigated
- [ ] Rate limits identified
- [ ] Access restrictions documented
- [ ] Intended collection method confirmed as permitted
- [ ] Evidence supporting the access decision recorded

Do not bypass CAPTCHA, authentication, access controls, or technical restrictions.

## 4. Data Availability

- [ ] Opportunity title available
- [ ] Provider available
- [ ] Description available
- [ ] Eligibility information available
- [ ] Education level available
- [ ] Field of study available
- [ ] Location restrictions available
- [ ] Funding details available
- [ ] Opening date available
- [ ] Deadline available
- [ ] Application URL available
- [ ] Official source URL available
- [ ] Updated date available

Unavailable fields must be recorded as unknown, not invented.

## 5. Data Quality

- [ ] Source information is sufficiently reliable
- [ ] Records can be traced to their source
- [ ] Duplicate handling is possible
- [ ] Expired opportunities can be identified where data permits
- [ ] Application URLs can be validated
- [ ] Eligibility information can be normalized safely
- [ ] Uncertainty can be preserved
- [ ] Source changes can be identified
- [ ] Verification status can be maintained accurately

## 6. Operational Suitability

- [ ] Collection method is technically feasible
- [ ] Collection frequency is reasonable
- [ ] Expected data volume is manageable
- [ ] Failure handling can be implemented
- [ ] Source changes can be detected
- [ ] Source freshness can be monitored
- [ ] Collection does not overload the source
- [ ] Collection can be safely repeated
- [ ] Duplicate records can be handled
- [ ] Collection outcomes can be reported

## 7. Approval Decision

Choose exactly one decision:

- Pending Review
- Approved
- Rejected
- Manual Access Only
- Requires Further Permission

Approval must be based on documented evidence.

A publicly accessible website is not automatically approved for automated collection.

## 8. Approval Record

- Source Name:
- Source ID:
- Official URL:
- Review Date:
- Reviewer:
- Access Method:
- Permission Evidence:
- Terms or Policy Reference:
- Known Restrictions:
- Available Data:
- Missing Data:
- Expected Collection Frequency:
- Decision:
- Decision Reason:
- Next Review Date:

## 9. Implementation Gate

A source connector may be implemented only when:

1. The source identity is verified.
2. The intended access method is documented.
3. Required permission is obtained or the method is confirmed permitted.
4. Data fields and limitations are understood.
5. Data quality requirements can be met.
6. Failure and freshness handling are planned.
7. The source approval decision is documented.
8. The source is registered with the correct approval status.
9. Automated tests cover source access and collection safeguards.

## 10. Registry and Collection Enforcement

The backend source registry is implemented in:

`backend/source_registry.py`

Source registry API:

- `GET /sources/`
- `GET /sources/{source_id}`

Collection endpoint:

- `POST /collection/run`

The collection endpoint checks that the requested source is registered and approved before processing its records.

The registry API is read-only and does not provide a public source approval mechanism.

Production deployment must include appropriate authentication, authorization, and administrative approval controls.

## 11. Project Policy

Unapproved sources must not be used for automated collection.

Candidate sources may be documented and researched without being treated as approved.

The local development source `m6-test-source` is approved exclusively for local pipeline testing. It does not represent a real-world approved opportunity source.

Demo records must remain clearly labeled and must never be represented as verified real opportunities.

## 12. Current Review Status

Real-world automated collection sources: Not yet approved.

Source registry and collection approval enforcement: Implemented.

First real source connector: Pending source research and approval.

Next task: Review candidate sources and identify the first suitable real source connector.
