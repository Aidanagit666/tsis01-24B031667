# Testing, security and quality

Test date: 2026-12-06. Implementation baseline: `145d84e`. Results distinguish student-reported manual tests, screenshots, static inspection and AI-executed simulations. See `tests.csv` for traceability to AC-01–AC-16. PASS applies to the stated test scope, not a certification of every non-functional requirement.

## Automated checks

Lighthouse results (Performance / Accessibility / Best Practices / SEO): local **99 / 100 / 100 / 100**; hosted **99 / 100 / 96 / 100**. Both exceed the Performance target of 85. The hosted audit reported a redirect from `i=1` to `i=2`; the reason for the Best Practices deduction was not isolated. The screenshots do not establish the audit device configuration. Accessibility score does not establish full WCAG conformance.

- [Local audit](evidence/testing/lighthouse-local.png)
- [Hosted audit](evidence/testing/lighthouse-hosted.png)
- [Storage and metadata simulation](evidence/testing/storage-simulation.txt): Node VM ran the controller supplied in terminal output and translation dictionaries from the V4 GitHub patch with mock DOM and throwing storage methods. English initialization, three language selections, title, description, html lang, active button state and representative text updates passed. Dictionary key parity passed. This original simulation is retained; an additional real Chromium DOM test with explicitly denied storage was subsequently executed offline.

## Manual user testing

The student reported six of six T5 checks passed: preference on reload, section retention, visible Tab focus, Enter activation, no horizontal scrolling at 375 px and mobile navigation. Eight of eight post-deployment checks passed: EN/RU/KK, images, five project links, 375 px layout, mobile menu and section navigation. Safari and Chrome were used during the project. English content and navigation remained readable with JavaScript disabled; see [evidence](evidence/testing/javascript-disabled.png).

An independent visitor reported that navigation was clear, all three languages worked, GitHub links worked and the mobile version was comfortable to use. No critical issues were reported. Tester identity is omitted. The following evidence is cropped to the relevant message; English summary is a translation/paraphrase, not an invented transcript: [feedback](evidence/testing/independent-user-feedback.png).

## Defects and corrections

Initial implementation was too sparse; subsequent iterations expanded content and improved the layout. A missing portrait was corrected in V4. GitHub links initially replaced the portfolio tab; the final links use `target="_blank"` and `rel="noopener noreferrer"`. The Kazakh About heading has a noncritical mid-word wrap in the hosted screenshot. The hosted Lighthouse redirect warning is documented rather than hidden. No claim is made that all defects have been eliminated.

## HTTPS, input validation, secrets, authentication, failure handling, backup

The public HTTPS page opened in the student browser. Static inspection of the reported HTML shows six HTTPS GitHub links with safe new-tab attributes; the controller validates language selection and inserts translated text via `textContent`. No authentication or contact form is intended. Language preference is the only application storage key; errors are caught. The deployed V4 used decorative empty alt attributes; the release candidate now provides nonempty localized descriptions for all three photographs. Source directory size was reported as 268K, not measured network transfer. The public content and screenshots should exclude private contacts, grades and credentials. The additional offline browser checks cover denied storage and 320–1920 px widths. Full history and linked-project security, actual hosted transfer, complete contrast and accessibility conformance, and final release tag verification remain outside this check scope. GitHub is the versioned source backup; hosting contains only website assets. Photo provenance is documented in LICENSES.md without asserting undocumented copyright clearance.

## Final archive inspection

The supplied source archive contains the three required language button markers, mobile menu marker, all eight required data-section markers, one main landmark, UTF-8 and viewport metadata, two deferred local scripts, one local stylesheet and three local image files. These static checks do not prove live behavior. An attempted additional headless Chromium run was blocked by the execution environment; no extra browser test results are claimed. See [attempt record](evidence/testing/final-browser-check.txt).

## Additional release-candidate verification — 6 December 2026

A direct review of the actual HTML, CSS, controller, translation data and local assets was performed. The first offline Chromium run exposed horizontal overflow at 320, 375 and 768 px in all languages: the timeline card's absolutely positioned decorative glow protruded beyond the viewport because timeline cards intentionally have visible overflow. The glow is now positioned inside the card; the timeline marker remains outside. A localized Kazakh About layout adjustment gives the long heading more space on desktop. All three photographs now have meaningful localized alt text.

The final offline Chromium 144.0.7559.96 run passed all 15 width/language combinations (320, 375, 768, 1440, 1920 px; KK/RU/EN), all mapped visible strings, ARIA labels and alt descriptions, page titles and descriptions, storage-denied initialization and language switching, image decoding, Escape/focus restoration, and English fallback without JS. No uncaught page errors were observed in this harness. The test uses inlined original stylesheet and image bytes and executes the source scripts in order; it does not test the network or hosted file loading. Reduced motion was emulated, not a complete motion or contrast audit.

- [Offline browser log](evidence/testing/offline-browser-check.txt) and [reproduction script](evidence/testing/offline-browser-test.py).
- [Direct source review](evidence/testing/source-review.txt): 11/11 scoped assertions passed; shipped source totals 261,550 bytes. No common credential patterns were found in shipped text. This is not a complete security audit and does not cover Git history or external repositories.
- The hosted screenshots and Lighthouse results document the previously deployed V4. The updated source must be uploaded and checked on InfinityFree by the student before the final tag; no new hosted result is claimed.
