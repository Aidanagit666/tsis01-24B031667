# Software design and UML — T3

Design proposal based on requirements commit `3acf9a6` and content/privacy commit `626f1a0`. This is a pre-implementation design, not evidence of completed testing or teacher approval.

## Sitemap and wireframes

The portfolio uses one document with eight required semantic content sections. Skills are nested in Subjects; achievements, teaching and hobbies in Activities. Navigation anchors remain unchanged across languages. See editable diagrams in `docs/diagrams/`: sitemap.mmd, desktop-wireframe.svg, mobile-wireframe.svg, use-case.puml, component.puml and language-sequence.puml.

The original visual direction is Deep Navy Editorial: navy #101C2C, secondary navy #192E44, ivory #F5F1EB, muted sand #C6B8A5. Use large system-serif headings and system sans-serif body text; whitespace, thin separators, asymmetric photo composition and restrained transitions. References inspire the visual language only; their assets and layout are not copied. Photographs are optional decorative or meaningful elements according to T2 clearance. No external icon library is planned. Contrast will be measured on the implemented interface.

## UML diagrams
- Use-case: a single Visitor actor interacts with ten use cases covering introduction, education, subjects and skills, activities and achievements, projects, future plans, language switching, navigation, professional links and privacy. Content maintenance is performed outside the website through source code editing.
- Component: static HTML shell, CSS, translation dictionaries, interaction controller, local images, browser storage and HTTPS host.
- Sequence: language selection, dictionary application, metadata update and optional storage, with graceful storage failure.

## Architecture and page structure

Static HTML5, CSS3 and vanilla JavaScript; no server application, database, authentication, analytics or runtime packages. Proposed release tree:

```text
src/
  index.html
  css/style.css
  js/translations.js
  js/main.js
  assets/images/    approved optimized derivatives only
```

Deploy the contents of `src/` to the InfinityFree `htdocs` directory; documentation, AI transcripts and submission artifacts are not uploaded to the website. Keep relative asset paths and HTTPS external links. Default English essential content is present directly in semantic HTML. JavaScript progressively enhances rather than hides default content. CSS uses flexible grids, fluid type, media queries and reduced-motion support.

## Navigation

Use semantic header, nav, main and footer, skip-to-content link, visible focus and stable anchor IDs. Required `data-section` values: intro, education, subjects, activities, projects, plans, contact, privacy. On narrow screens a labelled menu button (`data-testid="menu"`) controls navigation with aria-expanded; without JS navigation remains available. Use actual buttons for language controls (`data-testid="lang-kk"`, `lang-ru`, `lang-en`). Maintain the selected section when language changes; no navigation reload. External project links are included only after safety checks, with rel="noopener noreferrer" if opening a new tab.

## Language switching

Use one shared key schema for kk, ru and en. On initialization, read the stored language inside try/catch, accept only supported values, otherwise default to English. On selection, apply matching dictionary strings via textContent and approved attribute updates (alt, aria-label, title, meta description); set document.documentElement.lang, update the active button state, and optionally store the choice. Missing keys retain the default text and are defects to detect in testing. Do not use visitor input as HTML. Do not change section IDs or href fragments. UTF-8 and viewport metadata are mandatory. Check all essential strings and metadata in each language, including Kazakh characters. Without JS English remains readable; language switching requires JS.

## Storage

Only optional localStorage key `portfolio-language` (kk/ru/en) on the visitor device. No personal information or contact messages are collected by the application. Storage failure must not stop rendering or language switching during the current session. Hosting may process technical access logs; privacy notice will reflect the final implementation. Source is versioned in Git; approved images are resized and metadata stripped before publication.

## Design decisions and trade-offs

| ID | Decision | Alternative | Benefit | Trade-off / mitigation | Requirement |
|---|---|---|---|---|---|
| D01 | Static single-page site | Multi-page framework app | Simple hosting, navigation and deployment | Longer page; use semantic sections and anchor navigation | FR-01–07, FR-10, NFR-07 |
| D02 | Shared client-side dictionaries with English HTML fallback | Separate HTML per language | Consistent structure, less duplication | JS needed to switch; test key parity and fallback | FR-08, FR-09, FR-12 |
| D03 | Navy editorial visual style, system fonts | External font and animation libraries | Original visual identity, fewer requests | System font differences; test contrast and layout | NFR-01, NFR-02, NFR-06 |
| D04 | GitHub profile as contact, no form/accounts | Contact form or authentication | Minimal privacy and security exposure | No direct message form; clearly label professional link | FR-07, NFR-04, NFR-05 |
| D05 | Optimized local image derivatives | Full-resolution photos | Smaller transfer and no external image service | Some detail lost; check appearance, alt text and metadata | FR-11, NFR-06 |

## Reused components

No third-party code components, fonts or icons planned. System fonts are provided by the visitor OS, not redistributed. Original HTML/CSS/JS and AI-assisted code will be reviewed before release. Personal photos: see LICENSES.md and T2; exclude the artwork photograph unless cleared, and use only derivatives whose public distribution is authorized. External project links are references, not code reuse. Update LICENSES.md if any external component is actually incorporated.

## Verification plan

Map every acceptance criterion AC-01–AC-16 to executed tests in T6; additionally test 320/375 px layouts, keyboard controls, contrast, reduced motion, language key parity, blocked storage, disabled JS, safe links, asset transfer size and hosted HTTPS. Lighthouse performance >=85 and initial transfer below 1.5 MB are targets, not measured results. Teacher design checkpoint remains pending until actual feedback is received.

## Human Design Verification — 2026-12-06

The student rendered and inspected the AI-generated UML diagrams using the PlantUML online editor and reviewed the sitemap using Mermaid.

During the design review, the Author actor and the Maintain Approved Content use case were identified as outside the scope of the public static website.

The student updated the Use Case diagram source, removed the unnecessary actor and use case, and successfully rendered the revised diagram containing ten visitor use cases.

The component diagram, language-switching sequence diagram, sitemap, and desktop and mobile wireframes were visually reviewed.

### Review outcome

- Use Case Diagram: corrected and successfully rendered.
- Component Diagram: retained.
- Sequence Diagram: retained.
- Sitemap: retained.
- Desktop and mobile wireframes: reviewed as low-fidelity design prototypes.

Final consistency between the design and the implemented website will be verified during implementation and testing.

### Design verification evidence

- [Original Use Case](evidence/use-case-before.png)
- [Corrected Use Case](evidence/use-case-after.png)
- [Component Diagram](evidence/component.png)
- [Language Sequence Diagram](evidence/language-sequence.png)
- [Sitemap](evidence/sitemap.png)
- [Desktop Wireframe](evidence/desktop-wireframe.png)
- [Mobile Wireframe](evidence/mobile-wireframe.png)

## Design Evolution During Implementation — 2026-12-06

The original sitemap, wireframes and UML are retained as pre-implementation artifacts. The student approved the V4 visual design after iterative local review. The static architecture, eight section IDs and three-language model remain unchanged.

| Version | Observed issue or change | Evidence |
|---|---|---|
| V1 | Sparse content and repetitive cards | [Initial implementation](evidence/implementation-v1/) |
| V2 | Expanded education, learning areas, achievements and five projects | [Second iteration](evidence/implementation-v2/) |
| V3 | Revised hero typography, About Me, timeline and project illustrations; portrait still absent | [Third iteration](evidence/implementation-v3/) |
| V4 | Added three local portraits while preserving the approved V3 layout; added project links and new-tab behavior | [Desktop](evidence/desktop/), [Mobile](evidence/mobile/) |

The visual direction uses navy #101C2C, surface #192E44, ivory #F5F1EB, violet #B8A7FF and turquoise #83E5DF, with bold system typography, gradients, orbital decorations and translucent cards. These effects add visual complexity; responsive layout, contrast, reduced motion and transfer size remain quality checks. No new framework or backend was introduced. Browser screenshots support visual review, not a claim that all acceptance criteria passed.
