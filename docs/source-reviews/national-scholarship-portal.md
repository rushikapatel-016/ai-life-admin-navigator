National Scholarship Portal (NSP) — Source Review
Review Status: In Progress
Automated Collection Approval: NOT APPROVED
Review Date: 2026-12-28
Source ID: national-scholarship-portal
1. Source Identity
- Source Name: National Scholarship Portal (NSP)
- Website: https://scholarships.gov.in/
- Source Type: Government scholarship information portal
- Geographic Focus: India
- Potential Data Category: Scholarships and student financial assistance
- Potential Use in Project: Discovering and presenting scholarship opportunities to students
The NSP homepage displays Government of India and Ministry of Electronics & Information Technology branding.

The homepage observed during this review displayed Academic Year 2026–27, public announcements, policy links, contact/helpdesk information, and a last-updated reference of November 2026.

This is an initial homepage observation and does not independently establish the portal's ownership, data licensing terms, or automated access permissions.
2. Source Purpose
The National Scholarship Portal serves as a gateway for scholarship schemes offered through different ministries and participating government bodies.

It may be a useful source for the AI Life-Admin Navigator because the project aims to help students discover financial assistance opportunities and understand their eligibility.

However, suitability as a student-facing information source does not automatically mean suitability for automated data collection.
3. Initial Website Verification
Official Homepage:
https://scholarships.gov.in/

Initial observations:
- The homepage is accessible through a browser.
- Scholarship-related announcements and information are displayed.
- Academic Year 2026–27 was displayed during the review.
- The website provides policy pages and helpdesk/contact information.
Further independent verification of source ownership, available data interfaces, and collection permissions is required before approving an automated connector.
4. Terms and Conditions Review
Official Policy URL:
https://scholarships.gov.in/terms-conditions
Findings
The NSP terms indicate that:
- NSP acts as a gateway for scholarships offered by different ministries to eligible students.
- Website documents and information are provided for reference purposes and are not a legal document.
- NSP does not warrant the accuracy or completeness of the information.
- Website content may change without notice.
- Helpdesk contact information is provided.
Project Implications
The project must independently validate scholarship information before presenting it as reliable.

The project must not assume that website access or the availability of public information grants permission for automated extraction, bulk collection, storage, or redistribution.

The terms reviewed do not explicitly establish permission for scraping, bulk extraction, an API, or a public data feed.
5. Copyright Policy Review
Official Policy URL:
https://scholarships.gov.in/copyright-policy
Findings
The copyright policy states that website content may not be reproduced partially or fully without due permission from NSP.

It also indicates that:
- Source acknowledgement is required when content is referred to as part of another website.
- Content must not be used in misleading or objectionable contexts.
- Acknowledgement alone does not establish permission to reproduce content.
Project Implications
The project must not treat public accessibility or source attribution as sufficient authorization to reproduce scholarship descriptions or other protected content.

Before collecting or redistributing NSP content, the project must establish whether permission is required and whether an approved data access or reuse method is available.

Current Decision: No automated reproduction or collection approval.
6. Privacy Policy Review
Official Policy URL:
https://scholarships.gov.in/privacy-policy
Findings
The privacy policy discusses:
- Collection of personal information for particular purposes.
- Security measures for handling personal information.
- Information such as Aadhaar, mobile number, and date of birth.
- Controlled access, authorized users, encryption, and secure handling.
- NSP's statement that it does not sell or share volunteered personally identifiable information with third parties.
Project Implications
The AI Life-Admin Navigator collector must only collect publicly available scholarship opportunity information through an approved method.

It must not collect:
- Student Aadhaar information
- Personal mobile numbers
- Student dates of birth
- Portal login credentials
- Private student application records
- Other personally identifiable student information
The project's own student profile and eligibility data must remain separate from the source collection pipeline.
7. Disclaimer Review
Official Disclaimer URL:
https://scholarships.gov.in/disclaimer_New
Findings
The disclaimer states that NSP and associated agencies or entities assume no legal liability or responsibility for the accuracy, completeness, or usefulness of the information.
Project Implications
The project must not assume that published scholarship information is always complete, accurate, or current.

The system should:
- Retain source URLs and available evidence.
- Record collection and verification dates.
- Identify missing or uncertain information.
- Avoid inventing eligibility conditions or deadlines.
- Display appropriate uncertainty and review labels.
- Independently validate information before presenting it as verified.
8. Hyperlinking Policy Review
Official Policy URL:
https://scholarships.gov.in/hyperlinkPolicy_New
Findings
The hyperlinking policy indicates that:
- NSP may link to external websites for user convenience.
- NSP is not responsible for external website content or reliability.
- Listing an external link does not constitute endorsement.
- NSP cannot guarantee that external links will always work.
- NSP does not control the availability of external websites.
Project Implications
The project must independently check application URLs and external provider information.

An external scholarship provider linked by NSP must not automatically be treated as endorsed, verified, or permanently available.
9. Robots.txt and Sitemap Investigation
Review Date: 2026-12-28

The following standard endpoints were tested using PowerShell Invoke-WebRequest:
Robots.txt
URL:

https://scholarships.gov.in/robots.txt

Result:

The request returned the NSP custom HTTP 404 Page Not Found response.
Sitemap
URL:

https://scholarships.gov.in/sitemap.xml

Result:

The request returned the NSP custom HTTP 404 Page Not Found response.
Findings
- No crawler instructions were accessible through the tested robots.txt endpoint.
- No sitemap was accessible through the tested sitemap.xml endpoint.
- Both endpoints returned the portal's custom 404 response.
- These results do not establish that automated collection is permitted.
- These results also do not independently establish that automated collection is prohibited.
- No permission decision can be based solely on the absence of these files.
Project Implications
The project must not interpret missing crawler instructions or sitemap files as permission to scrape the portal.

Further investigation is required to identify an official API, public data feed, downloadable dataset, approved collection method, or written authorization.
10. Website Navigation and Announcement Page Investigation
Review Date: 2026-12-28
Site Map Page
URL:

https://scholarships.gov.in/siteMap

The site map page was requested using PowerShell Invoke-WebRequest and returned HTTP 200 with an HTML response of approximately 99,471 bytes.

The returned page exposed navigation links including:
- /student-announcements
- /institute-announcements
- /officer-announcements
- /studentFAQs
- /InstituteFAQs
- /onlineInstituteSearchIndex
- /ViewMoreAnnouncement
- /nsphelpdesk
- /pfmshelpdesk
A linked officer FAQ PDF was also observed:

/public/FAQ/DNO_SNO_FAQs_21122023_updated.pdf
Student Announcements Page
URL:

https://scholarships.gov.in/student-announcements

The page was requested using PowerShell Invoke-WebRequest and returned HTTP 200 with an HTML response of approximately 106,849 bytes.

After removing script/style elements and HTML tags from the returned response, announcement text was readable in the response body.

Observed content included scholarship application announcements, portal status and deadlines, state-specific information, applicant instructions, Aadhaar/OTR-related notices, and other student-facing guidance.

Examples observed during the review included PM-USP CSSS application information, PM YASASVI scheme announcements, AY 2026–27 portal information, OTR requirements, and applicant verification guidance.

These are observations from the page response at the time of the review. They are not independently verified current scholarship records.
Findings
- The site map is an HTML navigation page, not evidence of an API or structured data feed.
- Student announcement records appear in the returned HTML response and can be read through basic text extraction.
- The page response contains potentially useful public scholarship information.
- Technical visibility of announcement text does not establish permission for automated extraction, reproduction, or redistribution.
Project Implications
The announcement page may be technically suitable for further controlled investigation, but it must not be used as a real automated collection connector until source access and reuse approval are resolved.
11. All-Scholarships Listing Page Investigation
Review Date: 2026-12-28

Page URL:

https://scholarships.gov.in/All-Scholarships

The page was requested using PowerShell Invoke-WebRequest. The returned HTML was processed locally by removing script/style elements and HTML tags and decoding text.
Observed Listing Fields
The page text exposed scholarship listing information including:
- Scholarship name or title
- Ministry, department, or provider
- Merit-based or welfare-based classification
- Scheme opening date
- Student application deadline or status
- Defective application verification deadline or status
- Institute verification deadline or status
- DNO/SNO/MNO verification deadline or status
- Links to scheme specifications and FAQs, where available
The returned page included multiple schemes for Academic Year 2026–27, including examples such as PM CSSS, AICTE Pragati/Saksham/Swanath, PM YASASVI, UGC schemes, ICAR schemes, and schemes for various student categories.

The exact contents and dates observed are a page snapshot from the review session and must not be treated as independently verified current records.
Findings
- Scholarship listing information is present in the returned HTML response.
- Some listing records link to scheme guideline or FAQ documents.
- Some records may not expose a specification or FAQ link.
- The HTML response provides a promising technical source for structured extraction research.
- No API, bulk data feed, or automated access authorization was established by this test.
Project Implications
The listing page could inform a future connector design if an approved access method is established.

The collector would need to preserve source evidence and distinguish listing data from guideline-derived eligibility details.

Missing values must remain unknown. The collector must not infer deadlines, eligibility, award amounts, or application URLs from incomplete page records.
12. Scheme Guideline PDF Investigation
Review Date: 2026-12-28
Observed Guideline Links
The All-Scholarships page exposed links to scheme guideline and FAQ documents, including the following CSSS documents:
- CSSS Guidelines:
  https://scholarships.gov.in/public/schemeGuidelines/CSSS_GUIDLINES_07022024_updated.pdf
- CSSS FAQ:
  https://scholarships.gov.in/public/schemeGuidelines/FAQ_DOHE_CSSS.pdf
Other scheme records were also observed linking to guideline or FAQ PDFs.
CSSS PDF Retrieval Test
The CSSS guideline PDF was requested using PowerShell:
Invoke-WebRequest -Uri "https://scholarships.gov.in/public/schemeGuidelines/CSSS_GUIDLINES_07022024_updated.pdf" -UseBasicParsing
Observed response:
- HTTP status: 200
- Content-Type: application/pdf;charset=ISO-8859-1
- RawContentLength: 440308 bytes
The PDF was then downloaded locally with:
Invoke-WebRequest -Uri "https://scholarships.gov.in/public/schemeGuidelines/CSSS_GUIDLINES_07022024_updated.pdf" -OutFile ".\csss_guidelines.pdf"
The local file was verified using:
Get-Item .\csss_guidelines.pdf | Select-Object Name, Length
Observed result:
- File: csss_guidelines.pdf
- Length: 440308 bytes
PDF Text Extraction Test
The pypdf library was installed in the project's active virtual environment:
python -m pip install pypdf
Installed version observed: pypdf 7.4.2.

The following command successfully extracted text from the PDF:
python -c "from pypdf import PdfReader; r=PdfReader('csss_guidelines.pdf'); print('Total pages:', len(r.pages)); print('\n'.join((p.extract_text() or '') for p in r.pages))"
Observed result:
- Total pages: 4
- Text extraction completed.
- Extracted text was readable without OCR.
Extracted CSSS Information
The extracted guideline identifies the scheme as the PM-USP Central Sector Scheme of Scholarship for College and University Students (PM-USP CSSS), applicable for academic year 2022–23 onwards.

The text included the following information:
Information Area	Extracted Guideline Content
Scheme objective	Financial assistance to meritorious students from poor families pursuing higher studies
Scheme provider	Ministry of Education, Government of India
Class XII merit criterion	Above 80th percentile of successful candidates in the relevant stream and board
Course mode	Regular degree courses; correspondence, distance mode, and diploma courses excluded
Institution criterion	Institutions/courses recognized by AICTE and relevant regulatory bodies
Other assistance restriction	Applicants must not be availing specified other merit/state scholarship, fee waiver, or reimbursement schemes
Family income criterion	Gross parental/family income up to ₹4.5 lakh per annum
Renewal marks	At least 50% marks in the annual examination
Renewal attendance	At least 75% attendance
Graduation award	₹12,000 per annum for the first three years of college/university courses
Postgraduate award	₹20,000 per annum at postgraduate level
Five-year professional/integrated course	₹20,000 per annum in fourth and fifth year, subject to the guideline
B.Tech/B.E. award	₹12,000 per annum for years 1–3 and ₹20,000 in year 4, subject to the guideline
Application method	Online application through NSP
Payment method	Direct Benefit Transfer to the beneficiary's bank account
The PDF also includes scheme allocation, reservation, application verification, renewal, payment, institution, state government, and grievance information.
Important Data Quality Qualification
The guideline states that it is applicable from academic year 2022–23 onwards. Successful extraction establishes that the PDF is technically readable and contains scheme information; it does not independently establish that every amount, condition, or procedure is the latest applicable rule for AY 2026–27.

Any future record derived from this PDF must retain:
- The exact source document URL
- The document title or identifier
- The document's stated applicability period
- The date the project retrieved or reviewed it
- A review/verification status
- Any unresolved uncertainty about whether the guideline remains current
Findings
- The guideline PDF is publicly retrievable through a direct URL in the observed test.
- The PDF response has a recognizable PDF content type.
- The file downloads successfully.
- The PDF has four pages and its text can be extracted with pypdf.
- The document contains structured information useful for scholarship eligibility, award amount, renewal criteria, and application data design.
- The technical test does not establish permission to automate downloading, extract content in bulk, reproduce text, or redistribute derived content.
Project Implications
PDF extraction is a promising technical capability for a future approved source connector or document-review workflow.

It must not be treated as permission to automate NSP collection. Source approval and content reuse conditions remain unresolved.
13. Source Investigation Status
Investigation Area	Status	Finding
Homepage review	Reviewed	Scholarship gateway and public information observed
Terms and Conditions	Reviewed	No explicit scraping/API permission identified
Copyright Policy	Reviewed	Reproduction may require permission
Privacy Policy	Reviewed	Personal information and security requirements discussed
Disclaimer	Reviewed	Information accuracy and completeness are not guaranteed
Hyperlinking Policy	Reviewed	External links are not guaranteed or endorsed
Robots.txt	Tested	Custom 404 response
Sitemap.xml	Tested	Custom 404 response
HTML site map	Tested	HTTP 200; navigation links observed
Student announcements page	Tested	HTTP 200; announcement text present in returned HTML
All-Scholarships page	Tested	Listing information present in returned HTML
Guideline/FAQ links	Observed	Scheme document links exposed by listing page
CSSS guideline PDF retrieval	Tested	HTTP 200; PDF response; 440,308 bytes
CSSS PDF text extraction	Tested	4 pages extracted successfully using pypdf 7.4.2
Official API or public feed	Pending	Not yet confirmed
Downloadable public dataset	Pending	Not yet confirmed
Automated access permission	Pending	Not established
Written permission	Pending	Not obtained
Content reproduction/reuse permission	Pending	Not established
Connector approval	Not Approved	Real automated collection remains blocked by project approval gate
14. Required Data for the Project
If a suitable approved collection method is established, the project may need the following opportunity fields:
- Opportunity title
- Provider or scholarship authority
- Opportunity category
- Description
- Eligibility criteria
- Country
- Location
- Education level
- Academic field
- Funding amount or assistance details
- Opening date, if available
- Application deadline
- Official application URL
- Official source URL
- Source record identifier, if available
- Source last-updated date, if available
- Source document URL, if applicable
- Document applicability period, if available
- Collection timestamp
- Verification status
- Freshness status
Data Quality Rules
- Unknown values must remain unknown.
- Eligibility criteria must not be invented.
- Missing deadlines must not be guessed.
- Source URLs must be retained.
- Application URLs must be distinguished from information/source URLs.
- Collected records must pass validation before entering the catalog.
- Records must be deduplicated.
- Unverified information must not be labelled verified.
- Expired or stale opportunities must be handled through the project's freshness process.
- Document-derived information must retain its source document and applicability period.
- Listing page snapshots and guideline document evidence must be distinguished.
- A successful download or extraction must not automatically mark a scholarship as verified or current.
15. Access and Permission Review
Before approval, the project must establish:
1. Whether NSP provides an official API or public data feed.
2. Whether scholarship information can be downloaded in a structured format.
3. Whether automated collection is permitted.
4. Whether storage and display of collected information are permitted.
5. Whether scholarship descriptions or eligibility text may be reproduced.
6. Whether there are access restrictions, usage limits, or attribution requirements.
7. Whether written permission is required.
8. Whether an approved alternative source is available.
9. Whether guideline PDFs may be downloaded and processed automatically.
10. Whether derived factual fields may be stored and presented, and under what conditions.
Public website access is not sufficient evidence of automated collection permission.

The presence of HTML listing records or directly accessible PDF documents is not permission to automate collection or reproduce their content.

The absence of robots.txt or a sitemap is not permission to collect data.
16. Data Quality and Reliability Review
NSP information may be useful for discovery, but the portal's own terms and disclaimer indicate that information accuracy and completeness are not guaranteed.

The project must therefore implement:
- Schema validation
- Required-field validation
- URL validation
- Eligibility-data completeness checks
- Deadline validation
- Duplicate detection
- Source attribution
- Collection history
- Verification status
- Freshness monitoring
- Manual review for uncertain records
- Evidence tracking for guideline documents
- Applicability-period tracking for scheme documents
The project's eligibility engine must not treat missing criteria as satisfied.

A failed source check must not update the last successful verification timestamp.

A successful HTTP response or PDF text extraction must not by itself imply that the source content is current, approved, complete, or verified.
17. Technical Feasibility Review
Investigated
- Official homepage
- Terms and Conditions
- Copyright Policy
- Privacy Policy
- Disclaimer
- Hyperlinking Policy
- Standard robots.txt endpoint
- Standard sitemap.xml endpoint
- HTML site map page
- Student announcements page
- All-Scholarships listing page
- Listing page links to scheme guidelines and FAQs
- Direct CSSS guideline PDF retrieval
- Local CSSS guideline PDF file verification
- PDF text extraction using pypdf
Technically Demonstrated
- NSP pages tested return HTML responses containing visible scholarship/announcement text.
- Listing pages expose scheme details and document links in the tested response.
- The CSSS guideline PDF can be downloaded through the tested direct URL.
- The downloaded PDF can be parsed into readable text locally.
- The extracted text includes useful scheme eligibility, award, and renewal information.
Not Yet Established
- Official API availability
- Public scholarship data feed
- Approved bulk download method
- Permission for automated extraction
- Permission for data storage and redistribution
- Permission for guideline PDF downloading and processing at scale
- Permission to reproduce scholarship descriptions or eligibility text
- Stable structured record format
- Collection rate limits
- Official connector documentation
- Whether observed page and PDF URLs remain stable over time
Technical Decision
A real NSP connector must not be implemented or enabled until the required source approval conditions are satisfied.

The project's local test source remains available for development and pipeline testing only.

Technical feasibility and legal/permission approval are separate review outcomes.
18. Source Approval Decision
Source: National Scholarship Portal
Source ID: national-scholarship-portal

Current Status: In Progress
Automated Collection: NOT APPROVED
Approved for Production Connector: No
Reason
The portal may be relevant to the project's scholarship discovery objective, but the current review has not established a permitted automated access method or sufficient reuse authorization.

The copyright policy raises a specific concern about reproduction of website content without due permission.

The standard robots.txt and sitemap endpoints returned custom 404 responses and did not resolve the permission question.

HTML listing and announcement records are technically accessible in the tested responses, and a scheme guideline PDF can be downloaded and text-extracted. These findings establish technical feasibility for further investigation only; they do not establish permission for automated collection or content reuse.
Conditions for Reconsideration
Approval may be reconsidered after:
- An official API, data feed, or downloadable dataset is identified and reviewed; or
- Written permission or a clearly applicable official automated access policy is obtained; and
- Data collection, storage, display, and reuse conditions are understood; and
- Guideline/document processing conditions are understood; and
- Technical and data quality checks are completed; and
- The source registry is updated with the approved method and restrictions.
Until then, NSP must not be used as a real automated collection source.
19. Review History
Date	Action	Result
2026-12-28	NSP homepage reviewed	Initial source observations recorded
2026-12-28	Terms and Conditions reviewed	Accuracy disclaimer and reference-purpose information recorded
2026-12-28	Copyright Policy reviewed	Reproduction permission concern identified
2026-12-28	Privacy Policy reviewed	Personal information and security requirements recorded
2026-12-28	Disclaimer reviewed	Independent validation requirement identified
2026-12-28	Hyperlinking Policy reviewed	External link reliability and endorsement limitations recorded
2026-12-28	robots.txt endpoint tested	Custom HTTP 404 response
2026-12-28	sitemap.xml endpoint tested	Custom HTTP 404 response
2026-12-28	NSP site map page tested	HTTP 200; navigation links observed
2026-12-28	Student announcements page tested	HTTP 200; readable announcement text observed in HTML response
2026-12-28	All-Scholarships listing page tested	Scholarship listing fields and scheme document links observed in HTML response
2026-12-28	CSSS guideline PDF retrieval tested	HTTP 200; PDF content type; 440,308 bytes
2026-12-28	CSSS guideline PDF downloaded and verified	Local file csss_guidelines.pdf; 440,308 bytes
2026-12-28	pypdf installed and PDF text extracted	pypdf 7.4.2; four pages extracted successfully
2026-12-28	Source approval decision recorded	Automated collection remains NOT APPROVED
20. Next Review Action
Continue investigating whether NSP provides an official API, public data feed, structured downloadable dataset, or another explicitly approved automated access method.

If no suitable approved method is identified:
- Keep NSP unapproved for automated collection.
- Investigate an alternative official scholarship source.
- Record the evidence and approval decision before implementing a real connector.
Do not attempt to bypass portal restrictions or treat public accessibility as collection permission.
Review Owner: AI Life-Admin Navigator Project
Last Updated: 2026-12-28
Current Decision: NOT APPROVED FOR AUTOMATED COLLECTION