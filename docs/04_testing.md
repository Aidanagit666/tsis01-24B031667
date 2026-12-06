# Testing, security and quality

Test date: 2026-12-06. Implementation baseline: `145d84e`. Results distinguish student-reported manual tests, screenshots, static inspection and AI-executed simulations. See `tests.csv` for traceability to AC-01–AC-16. PASS applies to the stated test scope, not a certification of every non-functional requirement.

## Automated checks

Lighthouse results (Performance / Accessibility / Best Practices / SEO): local **99 / 100 / 100 / 100**; hosted **99 / 100 / 96 / 100**. Both exceed the Performance target of 85. The hosted audit reported a redirect from `i=1` to `i=2`; the reason for the Best Practices deduction was not isolated. The screenshots do not establish the audit device configuration. Accessibility score does not establish full WCAG conformance.

- [Local audit](evidence/testing/lighthouse-local.png)
- [Hosted audit](evidence/testing/lighthouse-hosted.png)
- [Storage and metadata simulation](evidence/testing/storage-simulation.txt): Node VM ran the controller supplied in terminal output and translation dictionaries from the V4 GitHub patch with mock DOM and throwing storage methods. English initialization, three language selections, title, description, html lang, active button state and representative text updates passed. Dictionary key parity passed. This is not a browser-level blocked-storage test; the real browser scenario remains unverified.

## Manual user testing

The student reported six of six T5 checks passed: preference on reload, section retention, visible Tab focus, Enter activation, no horizontal scrolling at 375 px and mobile navigation. Eight of eight post-deployment checks passed: EN/RU/KK, images, five project links, 375 px layout, mobile menu and section navigation. Safari and Chrome were used during the project. English content and navigation remained readable with JavaScript disabled; see [evidence](evidence/testing/javascript-disabled.png).

An independent visitor reported that navigation was clear, all three languages worked, GitHub links worked and the mobile version was comfortable to use. No critical issues were reported. Tester identity is omitted. The following evidence is cropped to the relevant message; English summary is a translation/paraphrase, not an invented transcript: [feedback](evidence/testing/independent-user-feedback.png).

## Defects and corrections

Initial implementation was too sparse; subsequent iterations expanded content and improved the layout. A missing portrait was corrected in V4. GitHub links initially replaced the portfolio tab; the final links use `target="_blank"` and `rel="noopener noreferrer"`. The Kazakh About heading has a noncritical mid-word wrap in the hosted screenshot. The hosted Lighthouse redirect warning is documented rather than hidden. No claim is made that all defects have been eliminated.

## HTTPS, input validation, secrets, authentication, failure handling, backup

The public HTTPS page opened in the student browser. Static inspection of the reported HTML shows six HTTPS GitHub links with safe new-tab attributes; the controller validates language selection and inserts translated text via `textContent`. No authentication or contact form is intended. Language preference is the only application storage key; errors are caught. Portraits supplement existing text and have empty alt attributes. Source directory size was reported as 268K, not measured network transfer. The public content and screenshots should exclude private contacts, grades and credentials. Full repository/history secret scanning, third-party linked repository audit, actual browser storage denial, measured initial transfer, explicit 320 px and 1920 px checks, complete contrast/reduced-motion checks and final release tag verification are not evidenced and remain outstanding or limited. GitHub is the versioned source backup; hosting contains only website assets. Photo provenance is documented in LICENSES.md without asserting undocumented copyright clearance.
