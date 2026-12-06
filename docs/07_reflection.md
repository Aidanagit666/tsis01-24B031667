# Reflection (400-600 words)

## From first prompt to launch

My goal was to create an original personal portfolio that presents my Information Systems studies, teaching experience, interests and academic projects in a professional way. I wanted the website to be useful to academic reviewers and other visitors rather than simply demonstrate an attractive landing page. The initial requirements and design documents helped me define eight sections, three languages, privacy boundaries and a lightweight implementation. I used ChatGPT to assist with requirements, design and code generation, while selecting the content and checking the results myself.

The first version established the basic structure, but it did not contain enough of the content and visual detail I wanted. I continued through four versions, expanding the presentation and refining the futuristic navy design. One important issue was that my photographs did not appear as intended in an intermediate version. The fourth version resolved that problem while preserving the visual direction I preferred. I also corrected the project descriptions and added the actual GitHub links. After noticing that the links opened in the same tab, I updated their attributes so visitors could explore projects without losing the portfolio.

## What I verified

I checked the English, Russian and Kazakh versions, navigation, project links and mobile layout. I tested language preference persistence, visible keyboard focus and keyboard activation. I disabled JavaScript and confirmed that the default English content remained readable. I also checked the public HTTPS deployment on InfinityFree after uploading the static files. All eight post-deployment checks I performed were successful. A separate visitor reported that the navigation, language switching, project links and mobile experience worked and that there were no critical issues in the scenarios checked.

The local Lighthouse results were 99 for performance and 100 for the other three categories. The hosted results were 99 for performance, 100 for accessibility, 96 for best practices and 100 for SEO. These are useful indicators, but they do not establish complete accessibility or security. I reviewed the storage error handling in the code, and an AI-assisted simulated test checked the fallback when storage operations throw. I kept that evidence separate from browser testing. An additional AI-assisted offline Chromium check then exposed horizontal overflow, which was corrected by containing a decorative timeline effect. The corrected candidate passed fifteen viewport and language combinations; localized image descriptions and metadata were also checked. The supplemental Gemini reviews provided suggestions, which I compared with the existing implementation rather than accepting automatically.

## Remaining limitations

A long Kazakh word wrapped awkwardly in the hosted V4; the updated candidate gives the heading more room, but needs hosted confirmation. InfinityFree also produced a redirect warning in the hosted Lighthouse report, and the exact cause of the best practices difference was not isolated. Full cross-browser coverage, a repository history security audit and detailed accessibility checks remain incomplete. The original full generation prompt has not been recovered; the later planning and implementation reviews are identified as retrospective, not original generation evidence. I cannot claim teacher approvals without actual checkpoint feedback.

## Next improvement

My next improvement would be a focused typography and accessibility pass, followed by a small repeatable set of browser checks for translation completeness, keyboard navigation and responsive layouts. I would keep the static architecture because it meets the scope without adding unnecessary dependencies. This project taught me that AI-generated code is only one part of software engineering: requirements, version control, human verification, evidence and an honest account of limitations are equally important.
