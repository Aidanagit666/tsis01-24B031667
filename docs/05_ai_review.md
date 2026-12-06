# AI workflow and agentic review

## Context given to the agent

Approved requirements, privacy scope, design sources, visual references, original HTML/CSS/JS architecture, four implementation iterations, browser screenshots, test observations and the supplied terminal output. ChatGPT assisted with design, implementation, debugging, review and documentation; student performed browser checks, selected content and deployed the site.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Use static HTML/CSS/JS with separate translation dictionaries | Accepted | Matches architecture and avoids runtime framework dependencies | `145d84e`, `src/js/translations.js`, TC-11 |
| R-02 | Use optional guarded localStorage and English fallback | Accepted | Language preference is optional and failure should not block content | `src/js/main.js`, TC-16–17 |
| R-03 | Use safe new-tab GitHub links | Accepted | Keeps portfolio available and isolates external navigation | `145d84e`, `src/index.html`, TC-21 |
| R-04 | Include Author actor and content maintenance in initial public use-case diagram | Corrected | Source editing occurs outside the static visitor interface; revised diagram has ten visitor use cases | `2c92a8a`, `docs/diagrams/use-case.puml`, before/after evidence |
| R-05 | Retain monogram placeholder instead of photographs in the initial implementation | Rejected for final version | Student requested original selected photographs and retained the V3 visual style; V4 displays them | `145d84e`, `docs/evidence/implementation-v3/screenshot-01.png`, `docs/evidence/desktop/v4-hero-en.png` |

## Human verification

The student reviewed diagrams, selected the final appearance and content, manually tested language and navigation, corrected link behavior, ran Lighthouse and deployed the website. Review findings are grounded in those actions; the simulated storage test was executed by AI in Node, not by the student in Chrome. Full conversation evidence belongs in `ai/exchange-*.md`; this table is not a substitute for exact prompts and complete responses.

## Supplemental Gemini review (6 December 2026)

Six post-implementation exchanges are recorded in `ai/`. Planning and implementation are retrospective assessments, not original generation evidence. Gemini could not inspect the repository or run the live site. The exact Gemini model was not recorded.

| ID | Suggestion | Decision | Reason | Evidence |
| --- | --- | --- | --- | --- |
| G-01 | Validate translation dictionary key parity | Accepted as verification | Existing simulation reports parity; no new CI guard implemented | `docs/evidence/testing/storage-simulation.txt`, exchange 05 |
| G-02 | Preserve static English fallback and guarded storage | Accepted | Existing code and test evidence support this approach | exchange 02–04, `src/js/main.js` |
| G-03 | Preserve zero-dependency static architecture | Accepted | Avoid unnecessary runtime and build complexity | exchange 05–06, `src/` |
| G-04 | Attribute the hosted Best Practices decrease to InfinityFree | Corrected | Redirect observed; exact cause of score decrease not verified | exchange 06, `docs/evidence/testing/lighthouse-hosted.png` |
| G-05 | Introduce a bundler/minifier | Rejected | Unnecessary for this scope; risks build drift | exchange 05 |
| G-06 | Refactor CSS and DOM guards; polish Kazakh wrapping | Deferred | Avoid untested last-minute changes to V4; known limitation remains | exchange 04–06 |

Gemini's final verdict was conditional GO, not unconditional approval or academic grading. The original planning baseline and V1–V4 evidence remain separate from these retrospective exchanges. The first usable output is retained; the author supplied a project share URL. The exact full original prompt is not independently recovered.

Test count clarification: the earlier `docs/tests.csv` contained 22 data rows; the final Gemini review prompt reported 21. Original prompt and response are retained unchanged.

## Direct source review and release corrections (ChatGPT, 6 December 2026)

Unlike the six supplemental Gemini exchanges, this review inspected actual source files and executed them in an offline Chromium DOM harness. Context: requirements.csv, HTML, CSS, controller, translation dictionary, existing test evidence and official guide. The review identified reproducible overflow and untranslated empty image alternatives; targeted corrections were applied and the same test harness rerun.

| ID | Suggestion | Decision | Reason | Evidence |
|---|---|---|---|---|
| R-06 | Contain decorative timeline glow without clipping the external timeline marker | Accepted | Reproduced document overflow at 320, 375 and 768 px; after fix all tested widths fit | src/css/style.css; TC-23; offline-browser-check.txt |
| R-07 | Add localized image alternative descriptions | Accepted | Strengthens FR-08 and AC-15 while preserving visual design | src/index.html; src/js/main.js; src/js/translations.js; TC-24 |
| R-08 | Give long Kazakh About heading more room | Accepted | Targeted layout adjustment instead of redesign; width regression checked | src/css/style.css; TC-23 |
| R-09 | Treat offline browser result as equivalent to hosted verification | Rejected | Inlined assets and mocked storage do not verify hosting or network | TC-23–27; deployment follow-up |

The student must verify the updated hosted files and accept the corrections before submission. No new teacher approval or independent human review of the patched candidate is claimed.
