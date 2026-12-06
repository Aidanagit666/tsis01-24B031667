# Requirements baseline — TSIS #01

Baseline draft: 5 December 2026. Prepared before website implementation; the student subsequently selected the V4 design; teacher feedback is not documented. Project: original trilingual personal portfolio. The author is a third-year Information Systems student at KBTU (study start: 2024).

## Target audience

- Course assessors: verify the required content, engineering process and evidence.
- Academic and professional visitors: understand the author's education, learning portfolio and selected projects.
- Peers and general visitors: explore interests and educational work on a phone or desktop.
- Kazakh-, Russian- and English-speaking visitors: access equivalent essential information.

## User goals

1. Understand the author's academic identity and interests quickly.
2. Explore education, subjects, activities, projects and plans through clear navigation.
3. Switch languages without losing the current section.
4. Use the site with a keyboard or on a narrow mobile screen.
5. Find an appropriate professional link without unnecessary disclosure of personal data.

## Scope

A static, single-page personal website with eight required sections: intro, education, subjects, activities, projects, plans, contact and privacy. Visual direction: original editorial minimalism, deep navy and ivory surfaces, muted steel-blue accents, generous whitespace, restrained animation and approved personal photographs. HTML, CSS and vanilla JavaScript with separate translation data. The site presents at least eight selected learning areas and selected academic projects (Smart Campus, AutoShop, Snake, PostgreSQL PhoneBook and Web Development, subject to verification), basketball and detective fiction, and approved informatics teaching experience (JUZ40, since 2025), three Employee of the Month recognitions and participation in mathematics and informatics olympiads. Future learning goals are frontend development and AI development, including accessible interfaces, AI-assisted engineering and responsible integration of AI features; these are aspirations, not claims of expertise. Exact school details and professional links must be reviewed for public suitability; no private student or learner data will appear. No authentication or data-collection form is planned.

## Constraints

- Individual original work; references guide visual direction only.
- Free InfinityFree hosting and free subdomain; HTTPS deployment.
- Three complete languages (kk, ru, en), UTF-8, required data-testid and data-section markers.
- Public course repository with prescribed file names and a final v1.0 tag; never commit secrets or private documents.
- Use only truthful, approved content; no grades or transcript information. Record image rights before adding images.
- Deadline: 6 December 2026, 23:59 UTC+5; mandatory MS Forms submission.
- Test outcomes, AI exchanges and supervision events must reflect actual evidence.

## Risks

| ID | Risk | Likelihood / impact | Mitigation |
|---|---|---|---|
| RK-01 | Missing or inaccurate translations | Medium / High | Shared keys; review all three languages; test metadata and text. |
| RK-02 | Excessive image weight or overflow | Medium / High | Resize and compress images; test 320 and 375 px. |
| RK-03 | Oversharing or unclear photo rights | Medium / High | Public-content review; record ownership and permission; omit private metadata and details. |
| RK-04 | AI-generated defects or invented claims | Medium / High | Review source and facts; run independent tests; retain actual AI exchanges. |
| RK-05 | Hosting or HTTPS delays | Medium / High | Start hosting setup early; verify hosted release and document limitations. |
| RK-06 | Missing required repository artifacts | Medium / High | Validate template structure, release tag and form fields before submission. |
| RK-07 | Schedule pressure | High / High | Prioritize mandatory scope; defer optional effects and report incomplete checks honestly. |

## Exclusions

Authentication, database, server-side forms, tracking/analytics, paid hosting, private documents, grades, personal phone/address, third-party learner data, and unverified achievements. No claim of professional AI expertise. No copied reference layouts or unauthorized assets.

## Functional requirements

- **FR-01**: Show a short introduction and a clear language selector on the home section.
- **FR-02**: Present KBTU, Information Systems, third year, study start year and previous schooling using approved public details.
- **FR-03**: Display at least eight selected learning areas with accurate descriptions and no grades.
- **FR-04**: Present hobbies, extracurricular activities and teaching experience using approved facts.
- **FR-05**: Present Smart Campus, AutoShop and other verified academic projects with accurate descriptions and safe project links where available.
- **FR-06**: Present future learning goals in frontend and AI development and plans for postgraduate study.
- **FR-07**: Provide a professional GitHub link and a short privacy statement.
- **FR-08**: Switch all essential text, navigation, buttons, image descriptions and page metadata among Kazakh, Russian and English.
- **FR-09**: Update html lang and retain the current section when switching languages.
- **FR-10**: Provide keyboard-accessible section navigation and a responsive mobile menu if needed.
- **FR-11**: Display approved optimized photographs with appropriate alternative text.
- **FR-12**: Keep essential content readable when optional enhancements fail, and provide a safe fallback when language storage is unavailable.

## Non-functional requirements

- **NFR-01**: Responsive layout from 320 to 1920 CSS pixels, including 375 px without horizontal overflow.
- **NFR-02**: Accessibility: semantic landmarks, visible keyboard focus, meaningful alt text, reduced-motion support and WCAG AA contrast targets.
- **NFR-03**: Usability: every required section reachable from navigation in at most two interactions; language selection in one interaction when visible.
- **NFR-04**: Privacy: no grades, transcripts, private contact details or unnecessary identifiers in public content; publish only approved images and links.
- **NFR-05**: Security: HTTPS, no credentials in source, no unsafe insertion of visitor input, safe external links.
- **NFR-06**: Performance: local optimized images; target total initial transfer below 1.5 MB and mobile Lighthouse performance >= 85.
- **NFR-07**: Maintainability: semantic HTML, shared CSS, separate translation data, documented structure, no runtime package dependencies.
- **NFR-08**: Compatibility: test current Chromium and at least one additional browser where available; document untested browsers.
- **NFR-09**: Internationalization: UTF-8, correct language metadata and complete Kazakh, Russian and English translations.
- **NFR-10**: Dependability: retain readable default content if scripting fails; version source and tag the final release.

## User stories and acceptance criteria

### US-01 (FR-01)
As a visitor, I want a clear introduction so I can understand the portfolio quickly.

- AC-01: Given the home section, When the page loads, Then an introduction and the language selector are visible.
- AC-02: Given the navigation, When I select a main section, Then I reach the corresponding section.

### US-02 (FR-02)
As an academic reviewer, I want education and selected subjects so I can understand the student’s background.

- AC-03: Given Education, When I read it, Then university, major, year of study and approved previous schooling are shown.
- AC-04: Given Subjects, When I read it, Then eight selected learning areas have descriptions and no grades.

### US-03 (FR-04)
As a visitor, I want to learn about interests and teaching experience without seeing private details.

- AC-05: Given Activities, When I read it, Then basketball and detective fiction are presented.
- AC-06: Given Activities, When I read it, Then approved teaching experience is described without exposing student data.

### US-04 (FR-05)
As a recruiter, I want to explore selected projects and future technical goals.

- AC-07: Given Projects, When I open it, Then Smart Campus, AutoShop and other published projects have accurate summaries and any published links work.
- AC-08: Given Plans, When I read it, Then frontend and AI development appear as future learning goals rather than completed achievements, alongside plans for postgraduate study.

### US-05 (FR-07)
As a visitor, I want a professional contact route and a clear privacy note.

- AC-09: Given Contact, When I follow the GitHub link, Then it opens the approved public profile over HTTPS.
- AC-10: Given Privacy, When I read it, Then the site explains data handling and does not disclose private contact details or grades.

### US-06 (FR-08)
As a multilingual visitor, I want to switch language without losing my place.

- AC-11: Given any main section, When I select each language, Then essential text and metadata change and html lang matches kk, ru or en.
- AC-12: Given a selected section and language, When I change language or revisit, Then the current section is preserved on switching and language preference is retained when storage is available.

### US-07 (FR-10)
As a mobile or keyboard visitor, I want accessible navigation and readable content.

- AC-13: Given a 375 px viewport, When I navigate the site, Then there is no horizontal scrolling and every section is reachable.
- AC-14: Given keyboard navigation, When I tab through controls, Then focus is visible and the controls operate without a mouse.

### US-08 (FR-11)
As a visitor, I want reliable images and a page that remains useful if enhancements fail.

- AC-15: Given approved images, When the page loads, Then images render with meaningful alt text or empty alt for decorative images.
- AC-16: Given blocked storage or disabled JavaScript, When I open the site, Then default essential content remains readable without a fatal error.

## Traceability coverage

| Requirement | Acceptance criteria or planned supplemental test |
|---|---|
| FR-01 | AC-01 |
| FR-02 | AC-03 |
| FR-03 | AC-04 |
| FR-04 | AC-05, AC-06 |
| FR-05 | AC-07 |
| FR-06 | AC-08 |
| FR-07 | AC-09, AC-10 |
| FR-08 | AC-11 |
| FR-09 | AC-11, AC-12 |
| FR-10 | AC-02, AC-13, AC-14 |
| FR-11 | AC-15 |
| FR-12 | AC-16 |
| NFR-01 | AC-13; extra viewport checks |
| NFR-02 | AC-14, AC-15; contrast/reduced-motion checks |
| NFR-03 | AC-01, AC-02, AC-11 |
| NFR-04 | AC-04, AC-06, AC-10; privacy review |
| NFR-05 | AC-09; HTTPS and source review |
| NFR-06 | Supplemental transfer-size and Lighthouse checks |
| NFR-07 | Supplemental repository and source structure review |
| NFR-08 | Supplemental browser compatibility checks |
| NFR-09 | AC-11, AC-12; translation review |
| NFR-10 | AC-16; release tag and backup verification |

## Backlog and iterations

Priority: Must / Should / Could. This table preserves the original plan. Actual iteration outcomes are recorded below.

| ID | Work item | Requirement | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Requirements, public content and privacy review | NFR-04 | Must | 1 |
| B-02 | Sitemap, wireframes, editable UML | FR-01–07 | Must | 1 |
| B-03 | Semantic section structure and default content | FR-01–07,10 | Must | 1 |
| B-04 | Original editorial visual styling | NFR-07 | Must | 1 |
| B-05 | Translation dictionaries, switcher, metadata | FR-08,09 | Must | 2 |
| B-06 | Responsive navigation and accessibility | FR-10,NFR-01,02 | Must | 2 |
| B-07 | Approved optimized images and fallback | FR-11,12 | Must | 2 |
| B-08 | Test all acceptance criteria and review security | NFR-01–10 | Must | 2 |
| B-09 | Agentic review and fixes | NFR-05,07 | Must | 2 |
| B-10 | InfinityFree HTTPS deployment and hosted checks | NFR-05,08,10 | Must | 3 |
| B-11 | Reports, slides, release tag and submission | NFR-10 | Must | 3 |
| B-12 | Restrained optional decorative transitions | NFR-02 | Could | 3 |

Iteration 1 — baseline and MVP: requirements, privacy, design and initial default-language prototype. Exit: required sections present and architecture documented.

Iteration 2 — multilingual quality: translations, mobile, image optimization, tests and agentic review. Exit: acceptance criteria tested, findings addressed or documented.

Iteration 3 — release: hosted verification, manual tester feedback, reflection, submission package and tagged release. Exit: submission checklist and MS Forms completed by the student.

Teacher checkpoints: record actual feedback, changes and dates in `docs/08_checkpoints.md`. No approval is claimed at baseline. Update this baseline if scope changes after review.

## Implementation scope update — 2026-12-06

The original baseline is retained for traceability. V4 evolves the visual direction to a futuristic navy design with violet and turquoise accents. The functional scope, requirement IDs, acceptance criteria and planned quality targets are unchanged. See the design evolution in `03_design.md`. Student visual acceptance of V4 is reported; teacher approval is not recorded.

## Iteration outcomes — 6 December 2026

Iteration 1 produced the requirements, privacy baseline, diagrams and initial prototype. Iteration 2 produced the V4 localized site, manual tests and AI review. Iteration 3 produced HTTPS deployment, independent visitor feedback, reports and additional release checks; the student must still tag and submit the final commit.
